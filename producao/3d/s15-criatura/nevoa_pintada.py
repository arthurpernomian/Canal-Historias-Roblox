"""Névoa "pintada" do S15 (24/12/2026): o mesmo clima da névoa de volume, por uma fração do tempo.

A névoa de volume (`cena1.nevoa`) fazia a placa andar passo a passo dentro de uma caixa de ar do tamanho do mar: 41 s por quadro em 1080, contra 13 s
sem ela [medido]. Com esta, 8,5 s em 1080 no OptiX [medido, 24/12/2026]. Aqui ela sai de duas partes quase de graça:
- **no céu**, o próprio céu vai para a cor da névoa perto do horizonte (o shader do mundo, pela direção do olhar);
- **em tudo o mais**, o compositor mistura a cor da névoa pela distância de cada ponto (passe Depth), mais forte rente à água (passe Position).

Uso: `import nevoa_pintada as NP; NP.aplica(cena)` depois de montar a cena, no lugar de `nevoa(cena)`.
"""
import bpy

COR = (0.13, 0.22, 0.20)      # cor linear da névoa (a mesma no céu e na distância, para o horizonte casar)
K_ALTO = 0.00015              # densidade geral (comparada quadro a quadro com a de volume, 24/12/2026)
K_BAIXO = 0.0001              # a mais rente à água (a de volume: 0,0009 × ruído médio de 0,5)
H_BAIXO = (90.0, 220.0)       # a névoa baixa vai de cheia (até 90) a nada (220) de altura
CEU = (-0.02, 1.0, 0.98, 0.7)   # no céu: do horizonte (fator 0,98) até o alto (0,7): as nuvens ficam bem apagadas


def _entrada(n, nome, tipo=None):
    for s in n.inputs:
        if s.name == nome and s.enabled and (tipo is None or s.type == tipo):
            return s
    return next(s for s in n.inputs if s.name == nome)


def ceu(cena, cor=COR, faixa=CEU):
    """Leva o céu à cor da névoa perto do horizonte; o alto continua com as nuvens, mais apagadas."""
    nt = cena.world.node_tree
    bg = next(n for n in nt.nodes if n.type == 'BACKGROUND')
    lk = bg.inputs['Color'].links[0]
    de = lk.from_socket
    nt.links.remove(lk)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    sz = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(tc.outputs['Generated'], sz.inputs[0])
    mr = nt.nodes.new('ShaderNodeMapRange')
    mr.interpolation_type = 'SMOOTHSTEP'
    nt.links.new(sz.outputs['Z'], mr.inputs[0])
    mr.inputs[1].default_value, mr.inputs[2].default_value, mr.inputs[3].default_value, mr.inputs[4].default_value = faixa
    mx = nt.nodes.new('ShaderNodeMix')
    mx.data_type = 'RGBA'
    nt.links.new(mr.outputs['Result'], _entrada(mx, 'Factor', 'VALUE'))
    nt.links.new(de, _entrada(mx, 'A', 'RGBA'))
    # a força do fundo multiplica a cor: a névoa entra dividida por ela, para sair igual à do compositor
    forca = bg.inputs['Strength'].default_value or 1.0
    _entrada(mx, 'B', 'RGBA').default_value = (cor[0] / forca, cor[1] / forca, cor[2] / forca, 1)
    nt.links.new(mx.outputs[2], bg.inputs['Color'])


def compositor(cena, cor=COR, k_alto=K_ALTO, k_baixo=K_BAIXO, h_baixo=H_BAIXO):
    vl = cena.view_layers[0]
    vl.use_pass_z = True
    vl.use_pass_position = True
    cena.render.use_compositing = True
    g = cena.compositing_node_group
    if g is None:                                       # sem acabamento: um grupo só com a névoa
        g = bpy.data.node_groups.new('nevoa_pintada', 'CompositorNodeTree')
        g.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor')
        g.nodes.new('CompositorNodeRLayers')
        saida = g.nodes.new('NodeGroupOutput')
        g.links.new(g.nodes[0].outputs['Image'], saida.inputs[0])
        cena.compositing_node_group = g
    n, ln = g.nodes, g.links
    rl = next(x for x in n if x.bl_idname == 'CompositorNodeRLayers')
    usam = [l.to_socket for l in rl.outputs['Image'].links]   # a névoa entra antes do acabamento (brilho, vinheta, cor)

    def mat(op, a, b=None, c=None):
        m = n.new('ShaderNodeMath')
        m.operation = op
        for i, v in enumerate((a, b, c)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                m.inputs[i].default_value = v
            else:
                ln.new(v, m.inputs[i])
        return m.outputs[0]

    d = rl.outputs['Depth']
    sz = n.new('ShaderNodeSeparateXYZ')
    ln.new(rl.outputs['Position'], sz.inputs[0])
    baixo = n.new('ShaderNodeMapRange')                 # 1 rente à água, 0 lá em cima
    baixo.interpolation_type = 'SMOOTHSTEP'
    ln.new(sz.outputs['Z'], baixo.inputs[0])
    baixo.inputs[1].default_value, baixo.inputs[2].default_value = h_baixo
    baixo.inputs[3].default_value, baixo.inputs[4].default_value = 1.0, 0.0
    k = mat('MULTIPLY_ADD', baixo.outputs['Result'], k_baixo, k_alto)        # densidade no ponto
    od = mat('MULTIPLY', d, k)                                              # quanto ar entre a câmera e o ponto
    fator = mat('SUBTRACT', 1.0, mat('EXPONENT', mat('MULTIPLY', od, -1.0)))
    nao_ceu = mat('LESS_THAN', d, 1.0e7)                                    # o céu já tem a névoa dele
    fator = mat('MULTIPLY', fator, nao_ceu)
    mx = n.new('ShaderNodeMix')
    mx.data_type = 'RGBA'
    ln.new(fator, _entrada(mx, 'Factor', 'VALUE'))
    ln.new(rl.outputs['Image'], _entrada(mx, 'A', 'RGBA'))
    _entrada(mx, 'B', 'RGBA').default_value = (*cor, 1)
    for s_ in usam:
        ln.new(mx.outputs[2], s_)


def aplica(cena, cor=COR, faixa=CEU, **kw):
    ceu(cena, cor, faixa)
    compositor(cena, cor, **kw)
