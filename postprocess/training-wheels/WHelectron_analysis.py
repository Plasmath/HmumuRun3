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

df_true = df.Filter("genWdecay == 11", "electron")

ROOT.gStyle.SetPalette(ROOT.kRainBow)

canvas = ROOT.TCanvas("c", "Distribution", 800, 600)
canvas.SetLogy()

h1 = ROOT.RDF.TH1DModel("h_dist", ";;Count", 50, 0, 20)

hist = df.Histo1D(h1, "leading_electron_pt");
hist_true = df_true.Histo1D(h1, "leading_electron_pt");

hstack = ROOT.THStack("hs", "Leading electron pt (zoomed in);;Count")
legend = ROOT.TLegend(0.65, 0.70, 0.88, 0.88)

hist.SetLineWidth(2)
hist_true.SetLineWidth(2)

hstack.Add(hist.GetPtr())
hstack.Add(hist_true.GetPtr())

legend.AddEntry(hist.GetPtr(),"All electrons","l")
legend.AddEntry(hist_true.GetPtr(),"From W boson","l")

#hstack.SetMaximum(10 * hstack.GetMaximum());

hstack.Draw("PLC nostack")
legend.Draw()

canvas.SaveAs("histogram.png");