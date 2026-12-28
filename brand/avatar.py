import cairocffi as C, math
Z=1024;s=C.ImageSurface(C.FORMAT_RGB24,Z,Z);c=C.Context(s)
c.set_source_rgb(.055,.065,.11);c.paint()
Y=(1,.78,.16);m=Z/2;R=375
# loop arrow: "run it again"
c.set_line_width(62);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(*Y)
a0=math.radians(-35);a1=math.radians(268);c.arc(m,m,R,a0,a1);c.stroke()
x,y=m+R*math.cos(a1),m+R*math.sin(a1)
c.move_to(x+135,y+4);c.line_to(x-12,y-92);c.line_to(x-12,y+100);c.close_path();c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(22);c.fill_preserve();c.stroke()
c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(290)
e=c.text_extents('10k');c.move_to(m-e[0]-e[2]/2,m-e[1]-e[3]/2);c.set_source_rgb(.96,.96,.93);c.show_text('10k')
s.write_to_png('profile-picture.png')
