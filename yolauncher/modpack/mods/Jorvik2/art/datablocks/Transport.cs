datablock ShapeBaseImageData( MountedCart) {
	id = 691;
	Object_typeID = 168;
	mountPoint = 2;
	shapefile = "art/models/3d/mobiles/transportation/cart/cart.dts";
	wheelRadius = 1.0;

	stateName[0] = "Lift";

	stateName[1] = "Transport";
	stateSound[1] = WagonSound;
};

//---------------------------- Wood Cart -----------------------------------
$Cart::wheelsAnimScale = 0.33;

// Drawn behind the horse when the Wood Cart (3017) is harnessed. id 707: free in vanilla (694, 701) and in
// every LiF-x mod (Knool-Pack 700/702/704-706, LogCart 695, this pack 691/703).
datablock AttachedShapeData(HarnessedWoodHorseCart)
{
	id = 707;
	objectTypeId = 3017;

	shapeFile = "yolauncher/modpack/mods/Jorvik2/art/models/3d/mobiles/transportation/woodcart/woodhorsecart.dts";
};

//---------------------------- Siege Tower-----------------------------------
datablock AttachedShapeData(HarnessedSiegeTower)
{
        id = 703;
        objectTypeId = 2520;
        
        shapeFile = "yolauncher/modpack/mods/Jorvik2/art/models/3d/mobiles/transportation/siegetower/siegetower.dts";
};
