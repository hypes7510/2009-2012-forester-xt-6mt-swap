import ctypes as C, sys
X=C.cdll.LoadLibrary('libX11.so.6')
X.XOpenDisplay.restype=C.c_void_p; X.XDefaultRootWindow.restype=C.c_ulong
X.XQueryTree.argtypes=[C.c_void_p,C.c_ulong,C.POINTER(C.c_ulong),C.POINTER(C.c_ulong),C.POINTER(C.POINTER(C.c_ulong)),C.POINTER(C.c_uint)]
X.XFetchName.argtypes=[C.c_void_p,C.c_ulong,C.POINTER(C.c_char_p)]
X.XSendEvent.argtypes=[C.c_void_p,C.c_ulong,C.c_int,C.c_long,C.c_void_p]
d=X.XOpenDisplay(b':0'); root=X.XDefaultRootWindow(d)
found=[]
def walk(w):
    r=C.c_ulong();p=C.c_ulong();ch=C.POINTER(C.c_ulong)();n=C.c_uint()
    nm=C.c_char_p()
    if X.XFetchName(d,w,C.byref(nm)) and nm.value and b'RomRaider' in nm.value and b'Logger' in nm.value: found.append((w,nm.value))
    if X.XQueryTree(d,w,C.byref(r),C.byref(p),C.byref(ch),C.byref(n)):
        for i in range(n.value): walk(ch[i])
walk(root); print(found)
if not found: sys.exit(1)
w=found[1][0] if len(found)>1 else found[0][0]
class BE(C.Structure):
    _fields_=[('type',C.c_int),('serial',C.c_ulong),('send_event',C.c_int),('display',C.c_void_p),('window',C.c_ulong),('root',C.c_ulong),('subwindow',C.c_ulong),('time',C.c_ulong),('x',C.c_int),('y',C.c_int),('x_root',C.c_int),('y_root',C.c_int),('state',C.c_uint),('button',C.c_uint),('same_screen',C.c_int),('pad',C.c_char*64)]
x,y=int(sys.argv[1]) if len(sys.argv)>1 else 352,int(sys.argv[2]) if len(sys.argv)>2 else 49
for t,mask,st in ((6,1<<6,0),(4,1<<2,0),(5,1<<3,1<<8)):
    e=BE(type=t,display=d,window=w,root=root,subwindow=0,time=0,x=x,y=y,x_root=x,y_root=y,state=st,button=1 if t!=6 else 0,same_screen=1)
    X.XSendEvent(d,w,1,mask,C.byref(e)); X.XFlush(d)
print('sent to',hex(w))
