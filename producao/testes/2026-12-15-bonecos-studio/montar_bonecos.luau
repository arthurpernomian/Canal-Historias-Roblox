-- Monta os 4 bonecos do S04 em Workspace.Bonecos_S04 (modo Edit). Itens do catálogo só vestidos em NPC: nada é comprado.
local Players = game:GetService("Players")
local AS = game:GetService("AssetService")
local A = Enum.AccessoryType
local C = Color3.fromRGB
local base
for _, i in ipairs(AS:GetBundleDetailsAsync(207791050449149).Items) do -- corpo "Blocky com Mãos"
	if i.Type == "UserOutfit" and not base then base = Players:GetHumanoidDescriptionFromOutfitIdAsync(i.Id) end
end
assert(base, "corpo com mãos não carregou")
for _, n in ipairs({"Bonecos_S04", "Provador"}) do
	local v = workspace:FindFirstChild(n)
	if v then v:Destroy() end
end
local pasta = Instance.new("Folder")
pasta.Name = "Bonecos_S04"
pasta.Parent = workspace

-- it: {id, tipo, ordem da camada (só roupa 3D)}; larg/prof/alt/cab: escalas do corpo; tam: tamanho geral
-- sobe: studs para cima por tipo; mochila: escala da mochila; tinta: cor sobre a textura do casaco
local defs = {
	{n="Kromo", x=6, larg=0.7, prof=0.8, alt=1.05, cab=0.95, tam=0.85, perna=1.35, pele=C(226,172,128), sobe={Hair=0.22, Hat=0.16}, mochila=Vector3.new(0.95,1,1.3), tinta=C(150,235,160),
		it={{138701181500409,A.Hat},{7067610701,A.Hair},{11665138858,A.Jacket,3},{86139628413403,A.Pants,2},{6473601330,A.Back},{130788598860582,A.LeftShoe,1},{76205335358629,A.RightShoe,1}}},
	{n="Nina", x=2, larg=0.7, prof=0.8, alt=1.05, cab=0.95, tam=0.88, pele=C(240,184,140), sobe={Hair=0.24, Hat=0.14}, meias=true, sardas=true,
		it={{73143972111648,A.Hair},{13854528345,A.Hat},{123169649271847,A.TShirt,2},{134858795099266,A.Shorts,3},{100141544685503,A.LeftShoe,1},{132086120109347,A.RightShoe,1}}},
	{n="Gervasio", x=-2, larg=0.8, prof=0.95, alt=1.05, cab=0.97, tam=1, perna=1.35, pele=C(232,168,120),
		it={{7611015444,A.Hair},{73845073141655,A.Face},{94450164136185,A.Jacket,3},{115596432460909,A.LeftShoe,1},{137596610366589,A.RightShoe,1}}},
	{n="Professora", x=-6, larg=0.7, prof=0.8, alt=1.05, cab=0.95, tam=1, perna=1.35, pele=C(201,138,90),
		it={{103262813804533,A.Hair},{9342217849,A.Sweater,3},{13842054078,A.Sweater,4},{100120486998388,A.DressSkirt,2},{84907940317256,A.LeftShoe,1},{76395502327280,A.RightShoe,1}}},
}

local function bloco(m, parte, nome, tam, desloc, cor, forma)
	local p = Instance.new("Part")
	p.Name, p.Size, p.Color, p.Material = nome, tam, cor, Enum.Material.SmoothPlastic
	p.Shape = forma or Enum.PartType.Block
	p.CanCollide, p.Massless = false, true
	p.CFrame = parte.CFrame * desloc
	p.Parent = m
	local w = Instance.new("WeldConstraint")
	w.Part0, w.Part1, w.Parent = parte, p, p
end

local function alongar(m, f) -- estica coxa e canela e refaz os encaixes do quadril, joelho e tornozelo
	for _, lado in ipairs({"Left", "Right"}) do
		local sup, inf, pe = m[lado.."UpperLeg"], m[lado.."LowerLeg"], m[lado.."Foot"]
		for _, p in ipairs({sup, inf}) do
			p.Size = p.Size * Vector3.new(1, f, 1)
			for _, a in ipairs(p:GetChildren()) do
				if a:IsA("Attachment") then a.Position = a.Position * Vector3.new(1, f, 1) end
				if a:IsA("Vector3Value") and a.Name == "OriginalSize" then a.Value = a.Value * Vector3.new(1, f, 1) end
			end
		end
		for _, j in ipairs({{m.LowerTorso, sup, "Hip"}, {sup, inf, "Knee"}, {inf, pe, "Ankle"}}) do
			local n = lado..j[3].."RigAttachment"
			j[2].CFrame = j[1][n].WorldCFrame * j[2][n].CFrame:Inverse()
		end
	end
end

for _, d in ipairs(defs) do
	local h = base:Clone()
	for _, p in ipairs({"HeadColor","TorsoColor","LeftArmColor","RightArmColor","LeftLegColor","RightLegColor"}) do h[p] = d.pele end
	h.Head = 0 -- cabeça clássica
	h.WidthScale, h.DepthScale, h.HeightScale, h.HeadScale = d.larg, d.prof, d.alt, d.cab
	local lista = {}
	for _, i in ipairs(d.it) do
		local e = {AssetId=i[1], AccessoryType=i[2], IsLayered=i[3] ~= nil}
		if i[3] then e.Order = i[3] end
		if d.sobe and d.sobe[i[2].Name] then e.Position = Vector3.new(0, d.sobe[i[2].Name], 0) end
		if i[2] == A.Back and d.mochila then e.Scale = d.mochila end
		table.insert(lista, e)
	end
	h:SetAccessories(lista, true)
	local m = Players:CreateHumanoidModelFromDescriptionAsync(h, Enum.HumanoidRigType.R15)
	m.Name = d.n
	m.Parent = pasta
	m.HumanoidRootPart.Anchored = true
	if d.tinta then
		for _, a in ipairs(m:GetChildren()) do
			local s = a:IsA("Accessory") and a.AccessoryType == A.Jacket and a:FindFirstChildWhichIsA("SurfaceAppearance", true)
			if s then s.Color = d.tinta end
		end
	end
	if d.meias then -- meia listrada roxo/amarelo e joelheira azul, presas na canela
		for _, lado in ipairs({"LeftLowerLeg", "RightLowerLeg"}) do
			local c = m[lado]
			local alt = c.Size.Y * 0.62
			for k = 0, 4 do
				bloco(m, c, "Meia", Vector3.new(c.Size.X + 0.04, alt / 5, c.Size.Z + 0.04),
					CFrame.new(0, -c.Size.Y / 2 + alt * (k + 0.5) / 5, 0), k % 2 == 0 and C(122,63,192) or C(255,210,58))
			end
			bloco(m, c, "Joelheira", Vector3.new(c.Size.X * 0.8, 0.42, 0.18), CFrame.new(0, c.Size.Y * 0.34, -c.Size.Z / 2 - 0.05), C(40,105,200))
		end
	end
	local f = m.Head:FindFirstChildOfClass("FaceControls") -- a expressão do rosto
	if f then
		f.LeftLipCornerPuller, f.RightLipCornerPuller = d.sorriso or 0.8, d.sorriso or 0.8
	end
	if d.sardas then
		local c = m.Head
		for _, s in ipairs({-1, 1}) do
			for _, p in ipairs({{0.28,-0.06},{0.36,-0.02},{0.36,-0.12}}) do
				bloco(m, c, "Sarda", Vector3.new(0.045, 0.045, 0.045), CFrame.new(s * p[1], p[2], -c.Size.Z / 2 + 0.01), C(190,115,70), Enum.PartType.Ball)
			end
		end
	end
	if d.perna then alongar(m, d.perna) task.wait(0.3) end
	m:ScaleTo(d.tam)
	local pe = m.LeftFoot.Position.Y - m.LeftFoot.Size.Y / 2
	m:PivotTo(CFrame.new(d.x, m:GetPivot().Position.Y - pe, 0)) -- pés no chão (y = 0)
end
