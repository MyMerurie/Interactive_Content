from PIL import Image
s=Image.new('RGB',(1900,1240),(228,210,180))
for n,p,w in (('alcove',(0,0),1240),('board',(1260,0),560),('plaque',(0,720),600),('plaqueg',(620,720),600),('tilel',(0,940),260)):
    im=Image.open('out/%s.png'%n);print(n,im.size,im.getbbox());im=im.convert('RGBA');im=im.resize((w,int(im.height*w/im.width)));s.paste(im,p,im)
s.save('sheet2.png')
