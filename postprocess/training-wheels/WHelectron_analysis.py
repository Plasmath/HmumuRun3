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

np_dict = df.AsNumpy(["electronParent","Electron_pt","Electron_eta"])
parents = np_dict["electronParent"]
pts = np_dict["Electron_pt"]
eta = np_dict["Electron_eta"]

pt_from_W = []
for i in range(len(parents)):
    fromW = [j for j in range(len(parents[i])) if parents[i][j] == 24] # W boson
    
    if len(fromW) == 0:
        continue
    
    max_pt = max([pts[i][j] for j in fromW])
    max_pt_index = list(np.asarray(pts[i])).index(max_pt)
    
    pt_from_W.append(eta[i][max_pt_index])

pt_from_W = np.array(pt_from_W, dtype=np.float64)

#histograms
h1 = ROOT.RDF.TH1DModel("h_dist", ";;Count", 100, -3.2, 3.2)

hist1 = df.Histo1D(h1, "leading_electron_eta")
hist2 = ROOT.TH1D("h", ";;Count", 100, -3.2, 3.2)
hist2.FillN(len(pt_from_W), pt_from_W, np.ones_like(pt_from_W))

# drawing everything
ROOT.gStyle.SetPalette(ROOT.kRainBow)

canvas = ROOT.TCanvas("c", "Distribution", 800, 600)
canvas.SetLogy()

hstack = ROOT.THStack("hs", "Leading electron eta;;Count")
legend = ROOT.TLegend(0.65, 0.70, 0.88, 0.88)

hist1.SetLineWidth(2)
hist2.SetLineWidth(2)

hstack.Add(hist1.GetPtr())
hstack.Add(hist2)

legend.AddEntry(hist1.GetPtr(),"All electrons","l")
legend.AddEntry(hist2,"From W boson","l")

#hstack.SetMaximum(10 * hstack.GetMaximum());

hstack.Draw("PLC nostack")
legend.Draw()

canvas.SaveAs("histogram.png");