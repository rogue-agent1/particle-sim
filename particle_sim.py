#!/usr/bin/env python3
"""particle_sim - 2D particle simulation with gravity and collisions."""
import sys, random, math, time, os
class Particle:
    def __init__(self, x, y, vx=0, vy=0, mass=1):
        self.x=x; self.y=y; self.vx=vx; self.vy=vy; self.mass=mass
def simulate(particles, w=60, h=25, steps=100, dt=0.1, gravity=9.8):
    for step in range(steps):
        for p in particles:
            p.vy+=gravity*dt; p.x+=p.vx*dt; p.y+=p.vy*dt
            if p.y>=h-1: p.y=h-1; p.vy*=-0.7
            if p.y<0: p.y=0; p.vy*=-0.7
            if p.x>=w-1: p.x=w-1; p.vx*=-0.7
            if p.x<0: p.x=0; p.vx*=-0.7
        os.system("clear" if os.name!="nt" else "cls")
        grid=[[" "]*w for _ in range(h)]
        for p in particles:
            r,c=int(p.y),int(p.x)
            if 0<=r<h and 0<=c<w: grid[r][c]="*"
        for row in grid: print("".join(row))
        print(f"Step {step+1}/{steps}")
        time.sleep(0.03)
if __name__=="__main__":
    n=int(sys.argv[1]) if len(sys.argv)>1 else 20
    particles=[Particle(random.uniform(5,55),random.uniform(0,10),
                        random.uniform(-5,5),random.uniform(-2,2)) for _ in range(n)]
    simulate(particles)
