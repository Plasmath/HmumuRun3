import ROOT
import numpy as np

dir_WmH = "/work/submit/chi11/HmumuRun3/ROOTFILES/Zinvcat/snapshot_mc_12_2024_Zinvcat.root"
dir_WpH = "/work/submit/chi11/HmumuRun3/ROOTFILES/Zinvcat/snapshot_mc_13_2024_Zinvcat.root"

df = (
    ROOT.RDataFrame("events", [dir_WmH,dir_WpH])
    .Define("leading_electron_pt", "ROOT::VecOps::Max(Electron_pt)")
    .Define("leading_electron_eta", "Electron_eta[ROOT::VecOps::ArgMax(Electron_pt)]")
    .Filter("leading_electron_pt > 0")
)

np_dict = df.AsNumpy(["electronParent","Electron_pt"])

pt_from_W = []

parents = np_dict["electronParent"]
pts = np_dict["Electron_pt"]

for i in range(len(parents)):
    fromW = [j for j in range(len(parents[i])) if parents[i][j] == 24] # W boson
    
    if len(fromW) == 0:
        continue
    
    pt_from_W.append(max([pts[i][j] for j in fromW]))

print(pt_from_W[:30])

data = [dfe,dfm,dft,dfq]
names = ["electron", "muon", "tau", "quark"]

h1 = ROOT.RDF.TH1DModel("h_dist", ";;Count", 50, 0, 300)

hists = df.Histo1D(h1, "leading_electron_pt") 

# Plot histograms
ROOT.gStyle.SetPalette(ROOT.kRainBow)

canvas = ROOT.TCanvas("c1", "Distributions", 800, 600)
canvas.SetLogy()

hstack = ROOT.THStack("hs", "PuppiMET_pt;Energy (GeV);Count")
legend = ROOT.TLegend(0.65, 0.70, 0.88, 0.88)

for i in range(len(hists)):
    #hists[i].SetLineColor(ROOT.kBlack)
    hists[i].SetLineWidth(2)
    
    hstack.Add(hists[i].GetPtr())
    legend.AddEntry(hists[i].GetPtr(),names[i],"l")

hstack.Draw("PLC nostack")
legend.Draw()

canvas.SaveAs("W_mumu_decay.png")