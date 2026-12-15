"""Os outros bonecos do S04 na base definitiva (boneco.py): Nina, Seu Gervásio e a professora.

As roupas são as do r6.py (teste R6 de 15/12): as mesmas imagens no torso; a manga e a calça ganham a sua própria
imagem, porque na base a mão e o sapato são peças à parte (no R6 eles eram pintados na ponta do braço e da perna).
Medidas na base: a manga vai de z 4,0 a 2,4 (1,6 stud) e a calça de z 2,02 a 0,46 (1,56 stud).
"""
import bpy  # noqa: F401  (carregado antes dos módulos do Blender)

import boneco
import estilo

r6 = estilo.r6


def _torso(roupa):
    return {'frente': roupa['tronco_frente'], 'tras': roupa['tronco_tras'], 'lado': roupa['tronco_lado'],
            'cima': roupa['tronco_cima'], 'baixo': roupa['tronco_cima']}


def nina(base=(0, 0, 0), nome='nina'):
    """Camiseta laranja de manga curta, jardineira jeans de short, meias listradas roxo e amarelo, tênis roxo,
    boné vermelho para trás, cabelo liso preto (a regra do cabelo) e sardas."""
    laranja, jeans, pele = '#ff7a1a', '#3d6fb5', '#f0b080'
    roupa = r6.roupa_nina()
    manga = r6.membro(laranja, cor_ponta=pele, ponta=0.52, facetas=False)
    calca = r6.membro(jeans, pele, None, meio=(0.32, 0.5), facetas=False,
                      listras=(0.0, 0.32, '#7a3fc0', '#ffd23a', 4))
    J, pele = boneco.boneco(nome, pele, _torso(roupa), manga, None, calca, '#7a3fc0', '#f2f2f2', base)
    boneco.cabeca(J, pele, [estilo.sardas()])
    r6.cabelo_nina(J, nome)
    return J


def gervasio(base=(0, 0, 0), nome='gervasio'):
    """O zelador: macacão azul com zíper, bolsos e cinto; punho azul-escuro; botina marrom; cabelo grisalho dos
    lados e bigode."""
    azul, escuro, pele = '#2b3fa8', '#1c2a78', '#e8a878'
    roupa = r6.roupa_gervasio()
    J, pele = boneco.boneco(nome, pele, _torso(roupa), azul, escuro, azul, '#6b4024', '#4a2c18', base)
    boneco.cabeca(J, pele)
    r6.cabelo_gervasio(J, nome)
    return J


def professora(base=(0, 0, 0), nome='prof'):
    """Blusa clara com casaco roxo aberto, saia escura até o joelho, sapato preto e coque castanho."""
    roxo, saia, pele = '#8a4fc8', '#3a3550', '#c98a5a'
    roupa = r6.roupa_professora()
    calca = r6.membro(saia, pele, None, meio=(0.0, 0.41), facetas=False)
    J, pele = boneco.boneco(nome, pele, _torso(roupa), roxo, None, calca, '#222222', '#3a3a3a', base)
    boneco.cabeca(J, pele)
    cabelo_prof(J, nome)
    return J


def cabelo_prof(J, nome='prof'):
    """Cabelo castanho liso preso: uma calota que cobre o alto e a nuca, risca no meio e o coque atrás.
    (Na prova de 15/12 o coque do r6.py, um bloco em cima da cabeça, parecia uma caixa.)"""
    from mathutils import Vector
    cab = J['cabeca']
    c = cab.matrix_world.translation
    m = estilo.mat_cor(nome + '_cabelo', '#4a2a18', 0.4)
    pecas = []
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.68, segments=40, ring_count=20, location=c + Vector((0, 0.06, 0.2)))
    calota = bpy.context.object
    calota.scale = (1.0, 1.0, 0.78)
    pecas.append(calota)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.62, segments=32, ring_count=16, location=c + Vector((0, 0.2, -0.05)))
    nuca = bpy.context.object
    nuca.scale = (1.0, 0.85, 0.9)
    pecas.append(nuca)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.34, segments=32, ring_count=16, location=c + Vector((0, 0.78, 0.32)))
    pecas.append(bpy.context.object)
    for o in pecas:
        o.data.materials.append(m)
        bpy.ops.object.select_all(action='DESELECT')
        o.select_set(True)
        bpy.context.view_layer.objects.active = o
        bpy.ops.object.shade_smooth()
        o.parent = cab
        o.matrix_parent_inverse = cab.matrix_world.inverted()
    return pecas
