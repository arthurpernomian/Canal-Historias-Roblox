-- Monta os 4 bonecos do S04 em Workspace.Bonecos_S04 (modo Edit). Itens do catálogo só vestidos em NPC: nada é comprado.
local Players = game:GetService("Players")
local AS = game:GetService("AssetService")
local MS = game:GetService("MarketplaceService")
local A = Enum.AccessoryType
local base
for _, i in ipairs(AS:GetBundleDetailsAsync(207791050449149).Items) do -- corpo "Blocky com Mãos"
	if i.Type == "UserOutfit" and not base then base = Players:GetHumanoidDescriptionFromOutfitIdAsync(i.Id) end
end
assert(base, "corpo com mãos não carregou")
local velha = workspace:FindFirstChild("Bonecos_S04")
if velha then velha:Destroy() end
local pasta = Instance.new("Folder")
pasta.Name = "Bonecos_S04"
pasta.Parent = workspace
-- {id, tipo, ordem da camada (só roupa 3D)}; sap = pacote do sapato
local defs = {
	{n="Kromo", x=-9, sap=53723576292466, pele=Color3.fromRGB(226,172,128), it={{16491034466,A.Hair},{16092775059,A.Jacket,3},{86139628413403,A.Pants,2},{6473601330,A.Back}}},
	{n="Nina", x=-3, sap=45363263538494, pele=Color3.fromRGB(240,184,140), it={{127351822617530,A.Hair},{13854528345,A.Hat},{123169649271847,A.TShirt,2},{134858795099266,A.Shorts,3}}},
	{n="Gervasio", x=3, sap=50852351778509, pele=Color3.fromRGB(232,168,120), it={{7611015444,A.Hair},{118376490698136,A.Face},{114858644495002,A.Shirt,3},{71723122174360,A.Pants,2}}},
	{n="Professora", x=9, sap=145434946369507, pele=Color3.fromRGB(201,138,90), it={{103262813804533,A.Hair},{9342217849,A.Sweater,3},{11702619395,A.Jacket,4},{118395964788909,A.DressSkirt,2}}},
}
for _, d in ipairs(defs) do
	for _, i in ipairs(AS:GetBundleDetailsAsync(d.sap).Items) do
		if i.Type == "Asset" then
			local t = MS:GetProductInfoAsync(i.Id).AssetTypeId
			if t == 70 then table.insert(d.it, {i.Id, A.LeftShoe, 1}) elseif t == 71 then table.insert(d.it, {i.Id, A.RightShoe, 1}) end
		end
	end
	local h = base:Clone()
	for _, p in ipairs({"HeadColor","TorsoColor","LeftArmColor","RightArmColor","LeftLegColor","RightLegColor"}) do h[p] = d.pele end
	h.Head = 0 -- cabeça clássica
	local lista = {}
	for _, i in ipairs(d.it) do
		local e = {AssetId=i[1], AccessoryType=i[2], IsLayered=i[3] ~= nil}
		if i[3] then e.Order = i[3] end
		table.insert(lista, e)
	end
	h:SetAccessories(lista, true)
	local m = Players:CreateHumanoidModelFromDescriptionAsync(h, Enum.HumanoidRigType.R15)
	m.Name = d.n
	m.Parent = pasta
	m:PivotTo(CFrame.new(d.x, 3, -30))
	m.HumanoidRootPart.Anchored = true
end
