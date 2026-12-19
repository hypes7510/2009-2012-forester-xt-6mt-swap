"""Run guard and firmware tests as Cortex-M Thumb instructions using Unicorn, without hardware."""
from pathlib import Path
import subprocess
from unicorn import Uc, UC_ARCH_ARM, UC_MODE_MCLASS, UC_MODE_THUMB
from unicorn.arm_const import UC_ARM_REG_SP,UC_ARM_REG_LR,UC_ARM_REG_PC,UC_ARM_REG_R0

here=Path(__file__).parent.resolve()
out=here/'build-tests'
out.mkdir(exist_ok=True)
for name in ('test_guard', 'test_main'):
    subprocess.run(['arm-none-eabi-gcc','-Wall','-Wextra','-Werror','-mcpu=cortex-m33',
                    '-mthumb','-mfloat-abi=soft','-ffreestanding','-nostdlib','-Og','-I',str(here/'mocks'),
                    '-Wl,-e,test,-Ttext=0x10000','-o','test.elf',str(here/(name+'.c'))],cwd=out,check=True)
    subprocess.run(['arm-none-eabi-objcopy','-O','binary','test.elf','test.bin'],cwd=out,check=True)
    entry=int.from_bytes((out/'test.elf').read_bytes()[24:28],'little')
    cpu=Uc(UC_ARCH_ARM, UC_MODE_THUMB|UC_MODE_MCLASS)
    cpu.mem_map(0x10000,0x20000)
    cpu.mem_write(0x10000,(out/'test.bin').read_bytes())
    cpu.reg_write(UC_ARM_REG_SP,0x2fff0)
    cpu.reg_write(UC_ARM_REG_LR,0x1f001)
    cpu.emu_start(entry|1,0x1f000,count=1000000)
    assert cpu.reg_read(UC_ARM_REG_PC)==0x1f000, 'test did not return'
    fail=cpu.reg_read(UC_ARM_REG_R0)
    assert fail==0, f'{name} failed with code {fail}'
    print(name, 'PASS')
msg='PASS. Arm guard and main-loop tests with simulated GPIO, stall, countdown and reboot. No physical timing or silicon verified.'
(here.parent/'reports/guard-tests.txt').write_text(msg+'\n')
print(msg)
