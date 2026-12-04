import ROOT
import numpy as np

dir_WmH = "/work/submit/chi11/HmumuRun3/ROOTFILES/Zinvcat/snapshot_mc_12_2024_Zinvcat.root"
dir_WpH = "/work/submit/chi11/HmumuRun3/ROOTFILES/Zinvcat/snapshot_mc_13_2024_Zinvcat.root"

df = ROOT.RDataFrame("events", [dir_WmH,dir_WpH])

dfe = df.Filter("genWdecay == 11", "electron")
dfm = df.Filter("genWdecay == 13", "muon")
dft = df.Filter("genWdecay == 15", "tau")
dfq = df.Filter("genWdecay <= 5", "quark") = ])

data = [dfe,dfm,dft,dfq]
names = ["electron", "muon", "tau", "quark"]

h1 = ROOT.RDF.TH1DModel("h_dist", ";;Count", 50, 0, 300)

hists = [d.Histo1D(h1, "PuppiMET_pt") for d in data]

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