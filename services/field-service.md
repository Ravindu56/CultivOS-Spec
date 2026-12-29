# field-service

Port 8082. Modules: registry, gis. The Slice 1 part is built. [Slice 1](../product/slice-1.md) and the [API contract](../api/field-service.yaml) cover FLD-1 to FLD-4, FLD-7 to FLD-11, and the farmer part of FLD-5.

| ID | Requirement | Phase |
|---|---|---|
| FLD-1 | Create, read and update a field owned by a farmer | 1 |
| FLD-2 | Store the boundary as a PostGIS geometry and accept GeoJSON | 1 |
| FLD-3 | Reject invalid polygons and locations outside Sri Lanka | 1 |
| FLD-4 | Record optional soil values (N, P, K, pH) with their date and source | 1 |
| FLD-7 | Record the land type, climatic zone and water source chosen by the farmer | 1 |
| FLD-8 | Record the district, agrarian service area and tank or scheme, from a reference list | 1 |
| FLD-9 | Record the size in the farmer's own unit without converting it | 1 |
| FLD-10 | Record optional land tenure | 1 |
| FLD-5 | Let a farmer see only their own fields, and an officer only assigned areas | 1; officers from Slice 2 |
| FLD-11 | Let a farmer delete a field, and tell other services when a field changes or is deleted | 1 |
| FLD-6 | Publish `field.registered` | When a consumer exists |
| FLD-12 | Record the ARPA division when the farmer knows it | 1, Slice 2 |
| FLD-13 | Show officers the fields in assigned areas without owner details, and record each view | 1, Slice 2 |
| FLD-14 | Record whether paddy land drains well: yes, no or not sure | 1, Slice 1b, proposed |
| FLD-15 | Record the main water source of Maha and of Yala | 1, Slice 1b, proposed |
| FLD-16 | Suggest the climatic zone and the usual soil pH from the place, once the map may be reused | 1, Slice 1b, proposed |
| GIS-1 | Return the fields of a region as GeoJSON | 2 |
| GIS-2 | Serve map layers through GeoServer | 2 |
| GIS-3 | Show planting totals on a map | 2 |

Farmers do not need to be verified to add a field.
