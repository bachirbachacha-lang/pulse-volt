"""The cars that drive by themselves (out/traffic.json): the same shapes as the parked cars, without the inside. The windows are dark, so nobody misses it."""
import json
from collections import Counter
import kit
from vehicles import car,van
KIND=[('Saloon',car,('saloon','paint_blue','char'),17,10.9),('Family',car,('suv','paint_blue','char'),16.8,10.8),('Small',car,('hatch','paint_blue','char'),13.8,7.8),('Pickup',car,('pickup','paint_blue','char'),18.6,12.6),('Taxi',car,('saloon','paint_yellow','char','taxi'),17,10.9),('Van',van,('paint_white','teal','BAY EXPRESS'),20,13.2)]
OUT={'Dash','DashTop','CarFloor','CarScreen','Wiper','IntakeBar','Intake','FogHole','FogLamp','MirrorGlass','InsideMirror','FuelCap','Exhaust','Fin','BonnetGap','RoofBarFoot','DoorLine2','Console','GrilleBar','Handle','LampRing','Cowl','BeltTrim','DayLight','SteeringWheel','DriverSeat','SeatTop','MirrorArm','LampSide','TaxiFoot','Diffuser','WheelRoof','BonnetFold','Aerial','PlateFrame','TailStrip','BootGap','BedRail','DoorBar','ArchLip','Hinge','RoofRib','DoorTrack','GateHandle','BedRib'}
def main():
    st={}; P=[]; info=[]
    for n,f,a,L,wb in KIND:
        b=kit.Kit(); f(b,*a); K=[p for p in b.parts if p['n'] not in OUT and 'seat' not in p]; paint=a[0] if f is van else a[1]; keep=[]
        for p in K:
            if p['n'].startswith('Seat') or p['n'] in('CarSeat','HeadRest','Cushion','Bolster','Stitch','Rim','Spoke','Column') or 'Wheel' in p['n'] and not p['n'].startswith('Wheel_'): continue
            q={k:v for k,v in p.items() if k not in('use','ua','tag','seat','weld','light','room')}; q['path']='TrafficCars/'+n
            if p['n']=='Chassis': q['n']='Root'
            if p['st']==paint and n not in('Taxi','Van'): q['n']='Paint'
            if p['st'] in('carglass','glass','glass_dark'): q['hx']='#1c242b'; q['tr']=0; q['mat']='SmoothPlastic'
            q['nc']=1; q['noq']=1; keep.append(q)
        S={k:v for k,v in kit.STY.items()} if hasattr(kit,'STY') else {}; print(n,len(b.parts),'->',len(keep),Counter(p['n'] for p in keep).most_common(40)); P+=keep; info.append(dict(name=n,length=L,wheelbase=wb))
        for p in keep: st[p['st']]=S.get(p['st'])
    json.dump(dict(parts=P,info=info,styles=sorted(st)),open('out/traffic.json','w')); print(len(P))
if __name__=='__main__': main()
