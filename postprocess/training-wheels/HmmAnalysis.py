import ROOT
import numpy as np

muon_mass = 0.1056583755 # in GeV

# Convert CMS coordinates to cartesian coordinates
def CMSToCartesian(pt, phi, eta):
    return pt * np.array([np.cos(phi),
                          np.sin(phi),
                          np.sinh(eta)])

def calculateMissingEnergy(pt1,phi1,pt2,phi2):
    return np.linalg.norm(np.array(
            [pt1*np.cos(phi1) + pt2*np.cos(phi2),
             pt1*np.sin(phi1) + pt2*np.sin(phi2)]))

#Calculate mass of dimuon emission
def calculateMass(entry):
    #momentum vectors
    p1 = CMSToCartesian(entry.Muon1_pt, entry.Muon1_phi, entry.Muon1_eta)
    p2 = CMSToCartesian(entry.Muon2_pt, entry.Muon2_phi, entry.Muon2_eta)
    norm_p1 = p1 @ p1 # squared length of p1
    norm_p2 = p2 @ p2 # squared length of p2
    
    #muon energies
    e1 = np.sqrt(norm_p1 + muon_mass*muon_mass)
    e2 = np.sqrt(norm_p2 + muon_mass*muon_mass)
    
    # mass = sqrt(E^2 - P^2)
    M = np.sqrt( ((e1+e2) * (e1+e2)) - ((p1+p2) @ (p1+p2)) )
    return M

def main():
    # ggH: /work/submit/chi11/HmumuRun3/ROOTFILES/ggHcat/snapshot_mc_11_2024_ggHcat.root
    # Zinv: /work/submit/chi11/HmumuRun3/ROOTFILES/Zinvcat/snapshot_mc_14_2024_Zinvcat.root
    
    # open snapshots
    dataggH  = ROOT.TFile.Open("/work/submit/chi11/HmumuRun3/ROOTFILES/ggHcat/snapshot_mc_11_2024_ggHcat.root")
    dataZinv = ROOT.TFile.Open(s)
    events_ggH = dataggH["events"]
    events_Zinv = dataZinv["events"]

    n_ggH = events_ggH.GetEntries() # number of entries
    n_Zinv = events_Zinv.GetEntries() # number of entries

    ggH_PuppiMET = events_ggH.PuppiMET_pt
    Zinv_PuppiMET = events_Zinv.PuppiMET_pt

    # top and bottom pads
    canvas = ROOT.TCanvas("c1", "Distributions", 1000, 1000)
    
    pad1 = ROOT.TPad("pad1", "Top pad", 0.0, 0.35, 1.0, 1.0)
    pad2 = ROOT.TPad("pad2", "Bottom pad", 0.0, 0.0, 1.0, 0.35)
    
    pad1.SetBottomMargin(0.1)
    pad2.SetTopMargin(0.02)
    pad2.SetBottomMargin(0.25)

    pad1.Draw()
    pad2.Draw()
    
    #pad 1: histograms (blue is ggH, red is answer)
    pad1.cd()
    weights = np.ones_like(pt_miss)
    h1 = ROOT.TH1D("h_dist", ";;Count", 150, 0, 400)
    h2 = ROOT.TH1D("h_dist", ";;Count", 150, 0, 400)

    h1.FillN(n, pt_miss, weights)
    h2.FillN(n, answers, weights)

    h1.SetLineColor(ROOT.kAzure + 2)
    h1.SetFillColorAlpha(ROOT.kAzure - 4, 0.35)
    h1.SetLineWidth(2)

    h2.SetLineColor(ROOT.kRed + 1)
    h2.SetFillColorAlpha(ROOT.kRed - 4, 0.35)
    h2.SetLineWidth(2)
    
    hstack = ROOT.THStack("hs", "Missing transverse energy;Energy (GeV);Count") #plot histograms with overlay
    hstack.Add(h1)
    hstack.Add(h2)

    legend = ROOT.TLegend(0.65, 0.70, 0.88, 0.88)
    legend.AddEntry(h1, "Calculated value", "l")
    legend.AddEntry(h2, "PuppiMET_pt", "l")
    
    hstack.Draw("HIST nostack")
    legend.Draw()
    
    # Ratio pad
    pad2.cd()
    ratio = h1.Clone()
    ratio.Divide(h2)
    ratio.GetYaxis().SetTitle("Ratio")
    ratio.GetYaxis().SetRangeUser(0.5,1.5)
    ratio.GetXaxis().SetTitle("Mass (GeV)")
    
    ratio.SetLineColor(ROOT.kBlack)
    ratio.SetFillColorAlpha(ROOT.kBlack, 0.0)
    ratio.SetLineWidth(2)
    
    ratio.Draw("HIST")
    
    # Draw with "nostack" (overlays them instead of stacking on top)
    
    canvas.Update()
    
    canvas.SaveAs("graph.png")

main()