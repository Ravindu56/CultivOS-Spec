# field-service

Port 8082. Modules: registry, gis. No code yet.

| ID | Requirement | Phase |
|---|---|---|
| FLD-1 | Create, read and update a field owned by a farmer | 1 |
| FLD-2 | Store the boundary as a PostGIS geometry and accept GeoJSON | 1 |
| FLD-3 | Reject invalid polygons and locations outside Sri Lanka | 1 |
| FLD-4 | Record soil values (N, P, K, pH) with their date and source | 1 |
| FLD-5 | Let a farmer see only their own fields, and an officer only assigned GN divisions | 1 |
| FLD-6 | Publish `field.registered` | 1 |
| GIS-1 | Return the fields of a region as GeoJSON | 2 |
| GIS-2 | Serve map layers through GeoServer | 2 |
| GIS-3 | Show GN divisions where too many fields plan the same crop | 2 |

The plan allows field registration only for verified farmers. Whether the pilot needs this is an [open question](../open-questions.md).
