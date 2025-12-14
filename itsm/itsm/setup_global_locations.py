#!/usr/bin/env python3
"""
Setup script for global locations and teams
Run with: bench --site site1.local execute itsm.setup_global_locations.setup
"""

import frappe

def setup():
    """Setup global locations and teams"""
    frappe.connect()
    frappe.set_user("Administrator")
    
    print("\n" + "="*70)
    print("🌍 SETTING UP GLOBAL LOCATIONS")
    print("="*70 + "\n")
    
    # Create locations
    locations = create_locations()
    
    # Create teams with coverage
    teams = create_teams(locations)
    
    # Summary
    print("\n" + "="*70)
    print("✅ SETUP COMPLETE!")
    print("="*70)
    print(f"\nCreated:")
    print(f"  - {len(locations)} Locations")
    print(f"  - {len(teams)} Teams")
    print("\n📖 Next steps:")
    print("  1. Go to ITSM Location (tree view)")
    print("  2. View the location hierarchy")
    print("  3. Go to ITSM Team")
    print("  4. See team coverage areas")
    print("  5. Create an incident with a location")
    print("  6. Watch auto-assignment work!")
    
    frappe.db.commit()


def create_locations():
    """Create sample global location hierarchy"""
    print("1. Creating Location Hierarchy...")
    
    locations = []
    
    # Helper function
    def create_location(data):
        if frappe.db.exists("ITSM Location", data["location_name"]):
            print(f"   ⚠️  {data['location_name']} already exists, skipping")
            return data["location_name"]
        
        try:
            loc = frappe.get_doc({
                "doctype": "ITSM Location",
                **data
            })
            loc.insert(ignore_permissions=True)
            locations.append(loc.name)
            print(f"   ✅ Created: {loc.location_name}")
            return loc.name
        except Exception as e:
            print(f"   ❌ Error creating {data['location_name']}: {str(e)}")
            return None
    
    # Root
    global_root = create_location({
        "location_name": "Global",
        "location_code": "GLOBAL",
        "location_type": "Region",
        "is_group": 1,
        "is_active": 1
    })
    
    # North America
    na_region = create_location({
        "location_name": "North America",
        "location_code": "NA",
        "location_type": "Region",
        "parent_location": global_root,
        "region": "North America",
        "is_group": 1,
        "is_active": 1
    })
    
    # USA
    usa = create_location({
        "location_name": "United States",
        "location_code": "USA",
        "location_type": "Country",
        "parent_location": na_region,
        "region": "North America",
        "country": "United States",
        "is_group": 1,
        "is_active": 1
    })
    
    # New York
    ny_city = create_location({
        "location_name": "New York",
        "location_code": "NYC",
        "location_type": "City",
        "parent_location": usa,
        "region": "North America",
        "country": "United States",
        "city": "New York",
        "state_province": "New York",
        "is_group": 1,
        "is_active": 1
    })
    
    ny_hq = create_location({
        "location_name": "New York HQ",
        "location_code": "NYC-HQ",
        "location_type": "Office",
        "parent_location": ny_city,
        "region": "North America",
        "country": "United States",
        "city": "New York",
        "address_line_1": "123 Main Street",
        "postal_code": "10001",
        "timezone": "America/New_York",
        "working_hours_start": "08:00:00",
        "working_hours_end": "18:00:00",
        "support_email": "support-ny@company.com",
        "support_phone": "+1-555-0100",
        "is_active": 1
    })
    
    # Los Angeles
    la_city = create_location({
        "location_name": "Los Angeles",
        "location_code": "LAX",
        "location_type": "City",
        "parent_location": usa,
        "region": "North America",
        "country": "United States",
        "city": "Los Angeles",
        "state_province": "California",
        "is_group": 1,
        "is_active": 1
    })
    
    la_office = create_location({
        "location_name": "Los Angeles Office",
        "location_code": "LAX-OFF",
        "location_type": "Office",
        "parent_location": la_city,
        "region": "North America",
        "country": "United States",
        "city": "Los Angeles",
        "address_line_1": "456 Pacific Ave",
        "postal_code": "90001",
        "timezone": "America/Los_Angeles",
        "working_hours_start": "09:00:00",
        "working_hours_end": "17:00:00",
        "support_email": "support-la@company.com",
        "is_active": 1
    })
    
    # Europe
    eu_region = create_location({
        "location_name": "Europe",
        "location_code": "EU",
        "location_type": "Region",
        "parent_location": global_root,
        "region": "Europe",
        "is_group": 1,
        "is_active": 1
    })
    
    # UK
    uk = create_location({
        "location_name": "United Kingdom",
        "location_code": "UK",
        "location_type": "Country",
        "parent_location": eu_region,
        "region": "Europe",
        "country": "United Kingdom",
        "is_group": 1,
        "is_active": 1
    })
    
    # London
    london_city = create_location({
        "location_name": "London",
        "location_code": "LON",
        "location_type": "City",
        "parent_location": uk,
        "region": "Europe",
        "country": "United Kingdom",
        "city": "London",
        "is_group": 1,
        "is_active": 1
    })
    
    london_office = create_location({
        "location_name": "London Office",
        "location_code": "LON-OFF",
        "location_type": "Office",
        "parent_location": london_city,
        "region": "Europe",
        "country": "United Kingdom",
        "city": "London",
        "address_line_1": "10 Downing Street",
        "postal_code": "SW1A 2AA",
        "timezone": "Europe/London",
        "working_hours_start": "09:00:00",
        "working_hours_end": "17:00:00",
        "support_email": "support-lon@company.com",
        "support_phone": "+44-20-1234",
        "is_active": 1
    })
    
    # Germany
    germany = create_location({
        "location_name": "Germany",
        "location_code": "DE",
        "location_type": "Country",
        "parent_location": eu_region,
        "region": "Europe",
        "country": "Germany",
        "is_group": 1,
        "is_active": 1
    })
    
    frankfurt_city = create_location({
        "location_name": "Frankfurt",
        "location_code": "FRA",
        "location_type": "City",
        "parent_location": germany,
        "region": "Europe",
        "country": "Germany",
        "city": "Frankfurt",
        "is_group": 1,
        "is_active": 1
    })
    
    frankfurt_office = create_location({
        "location_name": "Frankfurt Office",
        "location_code": "FRA-OFF",
        "location_type": "Office",
        "parent_location": frankfurt_city,
        "region": "Europe",
        "country": "Germany",
        "city": "Frankfurt",
        "timezone": "Europe/Berlin",
        "working_hours_start": "09:00:00",
        "working_hours_end": "17:00:00",
        "support_email": "support-fra@company.com",
        "is_active": 1
    })
    
    # Asia Pacific
    apac_region = create_location({
        "location_name": "Asia Pacific",
        "location_code": "APAC",
        "location_type": "Region",
        "parent_location": global_root,
        "region": "Asia Pacific",
        "is_group": 1,
        "is_active": 1
    })
    
    # Japan
    japan = create_location({
        "location_name": "Japan",
        "location_code": "JP",
        "location_type": "Country",
        "parent_location": apac_region,
        "region": "Asia Pacific",
        "country": "Japan",
        "is_group": 1,
        "is_active": 1
    })
    
    tokyo_city = create_location({
        "location_name": "Tokyo",
        "location_code": "TYO",
        "location_type": "City",
        "parent_location": japan,
        "region": "Asia Pacific",
        "country": "Japan",
        "city": "Tokyo",
        "is_group": 1,
        "is_active": 1
    })
    
    tokyo_office = create_location({
        "location_name": "Tokyo Office",
        "location_code": "TYO-OFF",
        "location_type": "Office",
        "parent_location": tokyo_city,
        "region": "Asia Pacific",
        "country": "Japan",
        "city": "Tokyo",
        "timezone": "Asia/Tokyo",
        "working_hours_start": "09:00:00",
        "working_hours_end": "18:00:00",
        "support_email": "support-tyo@company.com",
        "support_phone": "+81-3-1234",
        "is_active": 1
    })
    
    # Singapore
    singapore = create_location({
        "location_name": "Singapore",
        "location_code": "SIN",
        "location_type": "Country",
        "parent_location": apac_region,
        "region": "Asia Pacific",
        "country": "Singapore",
        "is_group": 1,
        "is_active": 1
    })
    
    singapore_office = create_location({
        "location_name": "Singapore Office",
        "location_code": "SIN-OFF",
        "location_type": "Office",
        "parent_location": singapore,
        "region": "Asia Pacific",
        "country": "Singapore",
        "city": "Singapore",
        "timezone": "Asia/Singapore",
        "working_hours_start": "09:00:00",
        "working_hours_end": "18:00:00",
        "support_email": "support-sin@company.com",
        "is_active": 1
    })
    
    frappe.db.commit()
    return locations


def create_teams(locations):
    """Create regional teams with location coverage"""
    print("\n2. Creating Regional Teams...")
    
    teams = []
    
    def create_team(data):
        team_name = data["team_name"]
        if frappe.db.exists("ITSM Team", team_name):
            print(f"   ⚠️  {team_name} already exists, skipping")
            return team_name
        
        try:
            team = frappe.get_doc({
                "doctype": "ITSM Team",
                **data
            })
            team.insert(ignore_permissions=True)
            teams.append(team.name)
            print(f"   ✅ Created: {team.team_name}")
            return team.name
        except Exception as e:
            print(f"   ❌ Error creating {team_name}: {str(e)}")
            return None
    
    # IT Support - Americas
    create_team({
        "team_name": "IT Support - Americas",
        "description": "IT support team covering North and South America",
        "team_lead": "Administrator",
        "is_active": 1,
        "primary_location": "New York HQ",
        "coverage_locations": [
            {"location": "New York HQ"},
            {"location": "Los Angeles Office"}
        ]
    })
    
    # IT Support - EMEA
    create_team({
        "team_name": "IT Support - EMEA",
        "description": "IT support team covering Europe, Middle East, and Africa",
        "team_lead": "Administrator",
        "is_active": 1,
        "primary_location": "London Office",
        "coverage_locations": [
            {"location": "London Office"},
            {"location": "Frankfurt Office"}
        ]
    })
    
    # IT Support - APAC
    create_team({
        "team_name": "IT Support - APAC",
        "description": "IT support team covering Asia Pacific region",
        "team_lead": "Administrator",
        "is_active": 1,
        "primary_location": "Tokyo Office",
        "coverage_locations": [
            {"location": "Tokyo Office"},
            {"location": "Singapore Office"}
        ]
    })
    
    frappe.db.commit()
    return teams


if __name__ == "__main__":
    setup()
