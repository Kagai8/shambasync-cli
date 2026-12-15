## Project folder and file structure 
shambasync-cli/
├── main.py                  # Application entry point & dashboard menu loop
├── models/                  # Domain classes, OOP relationships & JSON serialization
│   ├── __init__.py          # Package exports
│   ├── farmer.py            # Farmer class (Parent class for farm, one to many relationship, one farmer has many farms)
│   ├── farm.py              # Farm class (child class of Farmer, parent to Farm Asset, one to many relationship, oone farm has many assets)
│   ├── farm_asset.py        # FarmAsset base class (parent of subclasses(Livestock, Poultry, Crop Ploot), many to many relationship with care
                                tasks, many assests have many tasks)
│   ├── livestock.py         # Livestock subclass inheriting from FarmAsset
│   ├── crop_plot.py         # CropPlot subclass inheriting from FarmAsset
│   ├── poultry.py           # Poultry subclass inheriting from FarmAsset
│   └── care_task.py         # CareTask class (many to many relationship with FarmAsset)
├── cli/                     # User interaction, prompts & input validation
│   ├── auth_cli.py          # Farmer registration and login flows
│   ├── farm_cli.py          # Farm creation/switching and asset creation/viewing
│   ├── task_cli.py          # Care task assignment and schedule viewing
│   └── validators.py        # Reusable input validation helpers
├── database/
│   └── db.json              # Persistent JSON data store
├── log/
│   └── logger.py            # Application activity logger
└── README.md                # Project documentation & code mapping

## OOP Concepts and Object Relationships

### 1. One-to-Many Relationships
I implemented two One-to-Many relationships where a parent class keeps a list of its child objects and each child stores the parent's ID.

One Farmer owns many Farms. In models/farmer.py, each Farmer starts with an empty list self.farms = [] on line 14. Whenever a new farm is created, add_farm() on lines 47 to 51 attaches the farmer's ID to the farm (farm.farmer_id = self.farmer_id on line 49) and appends it to self.farms on line 51. On the child side, Farm stores self.farmer_id in models/farm.py on line 23.

One Farm holds many Farm Assets. In models/farm.py, each Farm keeps a list self.assets = [] on line 31. Calling add_asset() on lines 41 to 45 sets asset.farm_id = self.farm_id on line 43 and adds the asset to self.assets on line 45. On the child side, FarmAsset stores self.farm_id in models/farm_asset.py on line 21.

### 2. Many-to-Many Relationships
Many Farm Assets link to many Care Tasks. An asset such as a cow or crop plot can have multiple scheduled care tasks, and a single care task can apply to multiple assets. In models/farm_asset.py, each asset holds self.care_tasks = [] on line 26, and assign_task() on lines 28 to 32 adds the task to the asset while also calling task.add_asset(self) on line 32. On the other side, CareTask in models/care_task.py holds self.assets = [] on line 20 and uses add_asset() on lines 22 to 24 to record the asset without duplicates.

### 3. Inheritance
In models/farm_asset.py on lines 6 to 26, FarmAsset acts as the shared parent class defining all common fields (asset_id, farm_id, name, tag_code, acquired_date, notes, and care_tasks) and shared methods (assign_task, describe, to_dict, and from_dict) so I avoid repeating code.

Three child subclasses inherit from FarmAsset and call super().__init__(...) on line 21 in models/livestock.py, line 20 in models/crop_plot.py, and line 20 in models/poultry.py. Livestock (models/livestock.py, lines 5 to 25), CropPlot (models/crop_plot.py, lines 5 to 23), and Poultry (models/poultry.py, lines 5 to 23) each add their own specialized attributes and override describe() and to_dict() to format their own details.

### 4. Encapsulation
In models/farmer.py, sensitive user fields are stored in protected attributes (_full_name, _email, _password) and controlled through @property getters and setters so invalid data cannot be saved. Specifically, full_name on lines 16 to 23 rejects blank names, email on lines 25 to 33 normalizes casing and validates email format, and password on lines 35 to 42 enforces a minimum length of 6 characters, while verify_password() on lines 44 to 45 checks login attempts without exposing _password.

In models/farm.py, farm_title on lines 33 to 35 and formatted_location on lines 37 to 39 use @property so the Farm object handles its own display formatting cleanly.