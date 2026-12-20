# Hardware source

This directory will contain KiCad project, schematic, PCB layout, fabrication outputs and assembly data.

The repository is at architecture-definition stage. No fabricated-ready board is represented here. Do not order boards from placeholder footprints or estimated pinouts.

Layout targets: four copper layers; approximate 125 x 65 mm envelope pending enclosure; P4 module centrally placed; display FPC at top; USB-C at bottom; battery and charger outside antenna keepout; controls on perimeter; expansion connector accessible from enclosure side; SWD/JTAG/UART/boot test pads.

Release artifacts: BudgetBoy.kicad_pro, BudgetBoy.kicad_sch, BudgetBoy.kicad_pcb, Gerbers, drill files, BOM, centroid file and assembly drawing. All must describe the same released revision.