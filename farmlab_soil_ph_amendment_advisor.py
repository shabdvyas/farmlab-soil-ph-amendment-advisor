CROPS={"Potato":5.5,"Wheat":6.5,"Maize":6.2,"Soybean":6.4,"Cotton":6.8,"Alfalfa":7.0}
def lime_t_per_ha(current,target,buffer_factor=1.6):
    return max(0.0,(target-current))*buffer_factor
def sulphur_kg_per_ha(current,target):
    return max(0.0,(current-target))*450
if __name__=="__main__":
    for soil_ph in (4.8,5.6,7.9):
        print(f"\nSoil pH {soil_ph}:")
        for crop,target in CROPS.items():
            if soil_ph<target-0.2: advice=f"apply {lime_t_per_ha(soil_ph,target):.1f} t/ha lime"
            elif soil_ph>target+0.2: advice=f"apply {sulphur_kg_per_ha(soil_ph,target):.0f} kg/ha sulphur"
            else: advice="pH already suitable"
            print(f"  {crop:8s} target {target:.1f}: {advice}")
