---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 405
  human_in_the_loop: 6
  name: Entur Agentic Access
  operation_count: 922
  slug: entur-agentic-access
  summary_line: 922 operations · 405 acting · 6 human-in-the-loop
api_count: 37
apis:
- description: Core journey planning service built on OpenTripPlanner, providing departure boards for individual stops and point-to-point journey planning for all public transport in Norway, including real-time info
  name: Journey Planner (GraphQL)
  slug: journey-planner-v3
- description: GraphQL service providing real-time positions and status for public transport vehicles across Norway, including location, delays, occupancy and journey data, with subscriptions for streaming. Open API
  name: Vehicle Positions (GraphQL)
  slug: vehicles-v2
- description: 'Aggregation service for shared mobility data in Norway: real-time information about shared bikes, e-scooters and other mobility services from multiple operators. Open GraphQL API; requests must includ'
  name: Mobility (GraphQL)
  slug: mobility-v2
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The admin/bucket-invalidation API from Entur — 2 operation(s) for admin/bucket-invalidation.
  name: Entur Admin/bucket Invalidation API
  slug: entur-admin-bucket-invalidation-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The admin/cache API from Entur — 8 operation(s) for admin/cache.
  name: Entur Admin/cache API
  slug: entur-admin-cache-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The amount-of-price-unit-products API from Entur — 3 operation(s) for amount-of-price-unit-products.
  name: Entur Amount Of Price Unit Products API
  slug: entur-amount-of-price-unit-products-api
- baseURL: https://api.entur.io/sales
  baseurl_source: contract
  description: OpenAPI specification endpoints.
  name: Entur API Documentation API
  slug: entur-api-documentation-api
- baseURL: https://api.entur.io/customers/v2
  baseurl_source: contract
  description: Api for verify credentials, generate and update password.
  name: Entur Authentication admin API
  slug: entur-authentication-admin-api
- baseURL: https://api.entur.io/omsa/v1
  baseurl_source: contract
  description: Authentication endpoints for issuing OAuth tokens.
  name: Entur Authentication API
  slug: entur-authentication-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: A authtoken public key is used for validating a JSON Web Token (JWT), as defined in <a href="https://tools.ietf.org/html/rfc7519" target="_blank">RFC 7519</a>, included in the request from a BoB Clien
  name: Entur Authtoken Public Key API
  slug: entur-authtokenpublickey-api
- baseURL: https://api.entur.io/geocoder
  baseurl_source: contract
  conformant_ops: 1
  description: The Autocomplete API from Entur — 1 operation(s) for autocomplete.
  name: Entur Autocomplete API
  slug: entur-autocomplete-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The availability-conditions API from Entur — 2 operation(s) for availability-conditions.
  name: Entur Availability Conditions API
  slug: entur-availability-conditions-api
- baseURL: https://api.entur.io/shared-mobility/v1
  baseurl_source: contract
  description: The Booking API from Entur — 8 operation(s) for booking.
  name: Entur Booking API
  slug: entur-booking-api
- baseURL: https://api.entur.io/seating-manager
  baseurl_source: contract
  description: The capacities-controller API from Entur — 4 operation(s) for capacities-controller.
  name: Entur Capacities Controller API
  slug: entur-capacities-controller-api
- baseURL: https://api.entur.io/seating-manager
  baseurl_source: contract
  description: The capacity-controller-v-1 API from Entur — 1 operation(s) for capacity-controller-v-1.
  name: Entur Capacity Controller V 1 API
  slug: entur-capacity-controller-v-1-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The capped-discount-rights API from Entur — 3 operation(s) for capped-discount-rights.
  name: Entur Capped Discount Rights API
  slug: entur-capped-discount-rights-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Retrieve possible change options for an order.
  name: Entur Change Options API
  slug: entur-change-options-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The charging-moment-controller-v-1 API from Entur — 1 operation(s) for charging-moment-controller-v-1.
  name: Entur Charging Moment Controller V 1 API
  slug: entur-charging-moment-controller-v-1-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The charging-moments API from Entur — 2 operation(s) for charging-moments.
  name: Entur Charging Moments API
  slug: entur-charging-moments-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The charging-policies API from Entur — 1 operation(s) for charging-policies.
  name: Entur Charging Policies API
  slug: entur-charging-policies-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: Updated lists of valid codes to use for different properties
  name: Entur Codes API
  slug: entur-codes-api
- baseURL: https://api.entur.io/omsa/v1
  baseurl_source: contract
  description: Collection endpoints for retrieving resources and query results.
  name: Entur Collections API
  slug: entur-collections-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: Administer companies and workplaces within the personnel ticket system
  name: Entur Companies API
  slug: entur-companies-api
- baseURL: https://api.entur.io/seatingservices
  baseurl_source: contract
  description: The companion-for-seat-controller API from Entur — 2 operation(s) for companion-for-seat-controller.
  name: Entur Companion For Seat Controller API
  slug: entur-companion-for-seat-controller-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The companion-profiles API from Entur — 3 operation(s) for companion-profiles.
  name: Entur Companion Profiles API
  slug: entur-companion-profiles-api
- baseURL: https://api.entur.io/sales
  baseurl_source: contract
  description: Reduce the price of one or more orders to compensate customers without performing a full refund. Used when a price adjustment is sufficient instead of cancelling or refunding order lines.
  name: Entur Compensation API
  slug: entur-compensation-api
- baseURL: https://api.entur.io/sales
  baseurl_source: contract
  description: Configurations directly configurable by partners. E.g. Webhooks.
  name: Entur Configurations API
  slug: entur-configurations-api
- baseURL: https://api.entur.io/customers/v2/consents
  baseurl_source: contract
  description: Api for creating, fetching, modifying and deleting consents by admins
  name: Entur Consents admin API
  slug: entur-consents-admin-api
- baseURL: https://api.entur.io/customers/v2/consents
  baseurl_source: contract
  description: Api for creating, fetching, modifying and deleting given consents by clients
  name: Entur Consents client API
  slug: entur-consents-client-api
- baseURL: https://api.entur.io/customers/v2/consents
  baseurl_source: contract
  description: API for displaying all consent info (Data warehouse API)
  name: Entur Consents DWH API
  slug: entur-consents-dwh-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: API for handling loyalty program contracts.
  name: Entur Contracts client API
  slug: entur-contracts-client-api
- baseURL: https://api.entur.io/sales
  baseurl_source: contract
  description: Create and update credits. Create and execute credit transactions.
  name: Entur Credits API
  slug: entur-credits-api
- baseURL: https://api.entur.io/customers/v2
  baseurl_source: contract
  description: Api for creating, fetching and modifying customers account ids.
  name: Entur Customer accounts client API
  slug: entur-customer-accounts-client-api
- baseURL: https://api.entur.io/personalisation
  baseurl_source: contract
  description: Find information about memberships and status a customer might have in programs.
  name: Entur Customers API
  slug: entur-customers-api
- baseURL: https://api.entur.io/timetable/v1/timetable-management
  baseurl_source: contract
  description: Standard timetable dataset operations
  name: Entur Datasets API
  slug: entur-datasets-api
- baseURL: https://api.entur.io/seatingservices
  baseurl_source: contract
  description: The dated-service-journey-controller-beta API from Entur — 5 operation(s) for dated-service-journey-controller-beta.
  name: Entur Dated Service Journey Controller Beta API
  slug: entur-dated-service-journey-controller-beta-api
- baseURL: https://api.entur.io/seatingservices
  baseurl_source: contract
  description: The dated-service-journey-controller-v-1 API from Entur — 6 operation(s) for dated-service-journey-controller-v-1.
  name: Entur Dated Service Journey Controller V 1 API
  slug: entur-dated-service-journey-controller-v-1-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The day-types API from Entur — 3 operation(s) for day-types.
  name: Entur Day Types API
  slug: entur-day-types-api
- baseURL: https://api.entur.io/customers/v2
  baseurl_source: contract
  description: Endpoints deprecated in v2
  name: Entur Deprecated API
  slug: entur-deprecated-api
- baseURL: https://api.entur.io/omsa/v1
  baseurl_source: contract
  description: Discovery endpoints for landing page, conformance, and API metadata.
  name: Entur Discovery API
  slug: entur-discovery-api
- baseURL: https://api.entur.io/distance
  baseurl_source: contract
  description: The Distance API from Entur — 5 operation(s) for distance.
  name: Entur Distance API
  slug: entur-distance-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The distance-matrix-elements API from Entur — 4 operation(s) for distance-matrix-elements.
  name: Entur Distance Matrix Elements API
  slug: entur-distance-matrix-elements-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The distribution-channel-usages API from Entur — 1 operation(s) for distribution-channel-usages.
  name: Entur Distribution Channel Usages API
  slug: entur-distribution-channel-usages-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: A single domain name can be associated with each participant. The domain name is submitted to the metadata register in the participant registration process. It is used for dynamic key fetching via DNS
  name: Entur Domain Name API
  slug: entur-domainname-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: API for fetching employees in the personnel ticket system. An employee is the main entity of the pbsys system. They are hired by a Company and work at a WorkPlace. Employees are created from ImportedE
  name: Entur Employee API
  slug: entur-employee-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: Import employees from an external system to be added to the personnel ticket system
  name: Entur Employee import API
  slug: entur-employee-import-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The entitlement-given API from Entur — 2 operation(s) for entitlement-given.
  name: Entur Entitlement Given API
  slug: entur-entitlement-given-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The entitlement-products API from Entur — 1 operation(s) for entitlement-products.
  name: Entur Entitlement Products API
  slug: entur-entitlement-products-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: Manage EntitlementRequired instances. Defines what existing entitlement (e.g., a valid ticket) is required to purchase a product.
  name: Entur Entitlement Required API
  slug: entur-entitlement-required-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: API for handling personnel ticket entitlements.
  name: Entur Entitlements API
  slug: entur-entitlements-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The entitlements-required API from Entur — 2 operation(s) for entitlements-required.
  name: Entur Entitlements Required API
  slug: entur-entitlements-required-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Tag for example operations
  name: Entur Example API
  slug: entur-example-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The exchanging API from Entur — 4 operation(s) for exchanging.
  name: Entur Exchanging API
  slug: entur-exchanging-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The exchanging-possibilities API from Entur — 5 operation(s) for exchanging-possibilities.
  name: Entur Exchanging Possibilities API
  slug: entur-exchanging-possibilities-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The export API from Entur — 1 operation(s) for export.
  name: Entur Export API
  slug: entur-export-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: Administration of family members. Each family member must be connected to an employee
  name: Entur Family members API
  slug: entur-family-members-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The fare-day-types API from Entur — 3 operation(s) for fare-day-types.
  name: Entur Fare Day Types API
  slug: entur-fare-day-types-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The fare-frames API from Entur — 4 operation(s) for fare-frames.
  name: Entur Fare Frames API
  slug: entur-fare-frames-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The fare-products API from Entur — 1 operation(s) for fare-products.
  name: Entur Fare Products API
  slug: entur-fare-products-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The fare-quota-factors API from Entur — 2 operation(s) for fare-quota-factors.
  name: Entur Fare Quota Factors API
  slug: entur-fare-quota-factors-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The fare-sections API from Entur — 2 operation(s) for fare-sections.
  name: Entur Fare Sections API
  slug: entur-fare-sections-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The fare-structure-element-usages API from Entur — 1 operation(s) for fare-structure-element-usages.
  name: Entur Fare Structure Element Usages API
  slug: entur-fare-structure-element-usages-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The fare-structure-elements API from Entur — 8 operation(s) for fare-structure-elements.
  name: Entur Fare Structure Elements API
  slug: entur-fare-structure-elements-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: A fare table holds the price(s) that a product references. A flat price is a table with a single selector-less entry; per-zone or per-distance pricing use the same shape with selector fields filled in
  name: Entur Fare table API
  slug: entur-fare-table-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The fare-table-usages API from Entur — 1 operation(s) for fare-table-usages.
  name: Entur Fare Table Usages API
  slug: entur-fare-table-usages-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The fare-tables API from Entur — 8 operation(s) for fare-tables.
  name: Entur Fare Tables API
  slug: entur-fare-tables-api
- baseURL: https://api.entur.io/distance
  baseurl_source: contract
  description: The Fare Zone API from Entur — 3 operation(s) for fare zone.
  name: Entur Fare Zone API
  slug: entur-fare-zone-api
- baseURL: https://api.entur.io/stop-places/v1/read
  baseurl_source: contract
  description: Access fare zone definitions and boundaries used for ticket pricing calculations. Query by authority or specific zones.
  name: Entur Fare Zones API
  slug: entur-fare-zones-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Services related to fees on order.
  name: Entur Fees API
  slug: entur-fees-api
- baseURL: https://api.entur.io/timetable/v1/timetable-management
  baseurl_source: contract
  description: Flexible transport dataset operations
  name: Entur Flexible Transport API
  slug: entur-flexible-transport-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The frequencies-of-use API from Entur — 3 operation(s) for frequencies-of-use.
  name: Entur Frequencies Of Use API
  slug: entur-frequencies-of-use-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The fulfilment-methods API from Entur — 2 operation(s) for fulfilment-methods.
  name: Entur Fulfilment Methods API
  slug: entur-fulfilment-methods-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The general-groups-of-entities API from Entur — 3 operation(s) for general-groups-of-entities.
  name: Entur General Groups Of Entities API
  slug: entur-general-groups-of-entities-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The generic-parameter-assignments API from Entur — 5 operation(s) for generic-parameter-assignments.
  name: Entur Generic Parameter Assignments API
  slug: entur-generic-parameter-assignments-api
- baseURL: https://api.entur.io/stop-places/v1/read
  baseurl_source: contract
  description: Query topographic places (municipalities, counties, countries) and tariff zones for geographic and administrative boundaries.
  name: Entur Geographic Areas API
  slug: entur-geographic-areas-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The geographical-intervals API from Entur — 6 operation(s) for geographical-intervals.
  name: Entur Geographical Intervals API
  slug: entur-geographical-intervals-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The geographical-structure-factors API from Entur — 2 operation(s) for geographical-structure-factors.
  name: Entur Geographical Structure Factors API
  slug: entur-geographical-structure-factors-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The geographical-structure-factors-usages API from Entur — 1 operation(s) for geographical-structure-factors-usages.
  name: Entur Geographical Structure Factors Usages API
  slug: entur-geographical-structure-factors-usages-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The group-of-distance-matrix-elements API from Entur — 2 operation(s) for group-of-distance-matrix-elements.
  name: Entur Group Of Distance Matrix Elements API
  slug: entur-group-of-distance-matrix-elements-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The group-tickets API from Entur — 4 operation(s) for group-tickets.
  name: Entur Group Tickets API
  slug: entur-group-tickets-api
- baseURL: https://api.entur.io/stop-places/v1/read
  baseurl_source: contract
  description: Access logical groupings of stop places and fare zones for organizational and operational purposes.
  name: Entur Groupings API
  slug: entur-groupings-api
- baseURL: https://api.entur.io/clearing
  baseurl_source: contract
  description: Create and manage settlements to be cleared by CLEOS
  name: Entur Incoming Settlements API
  slug: entur-incoming-settlements-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The interchangings API from Entur — 3 operation(s) for interchangings.
  name: Entur Interchangings API
  slug: entur-interchangings-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: A participant API implementation is made accessible to other participants through interface endpoints. A general description of each type of endpoint can be found in the <a href="https://samtrafiken.a
  name: Entur Interface Endpoint API
  slug: entur-interfaceendpoint-api
- baseURL: https://api.entur.io/inventory
  baseurl_source: contract
  description: The Inventory Admin API from Entur — 9 operation(s) for inventory admin.
  name: Entur Inventory Admin API
  slug: entur-inventory-admin-api
- baseURL: https://api.entur.io/inventory
  baseurl_source: contract
  description: The Inventory Client API from Entur — 7 operation(s) for inventory client.
  name: Entur Inventory Client API
  slug: entur-inventory-client-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: An issuer signature constraint lets a participant grant other participants (sales channels) permission to sign tickets issued by the participant. The purpose of issuer signature constraint is to contr
  name: Entur Issuer Signature Constraint API
  slug: entur-issuersignatureconstraint-api
- baseURL: https://api.entur.io/product/v1
  baseurl_source: contract
  description: The Items API from Entur — 2 operation(s) for items.
  name: Entur Items API
  slug: entur-items-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The journey-patterns API from Entur — 3 operation(s) for journey-patterns.
  name: Entur Journey Patterns API
  slug: entur-journey-patterns-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The luggage-allowances API from Entur — 3 operation(s) for luggage-allowances.
  name: Entur Luggage Allowances API
  slug: entur-luggage-allowances-api
- baseURL: https://api.entur.io/personalisation
  baseurl_source: contract
  description: Information and management of members in a program.
  name: Entur Members API
  slug: entur-members-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The meta-data API from Entur — 2 operation(s) for meta-data.
  name: Entur Meta Data API
  slug: entur-meta-data-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: An MTB public key is used for validating the issuer signature attached to an MTB. MTB keys are immutable. More information about MTB key management and algorithms can be found in <a href="https://bitb
  name: Entur Mtb Public Key API
  slug: entur-mtbpublickey-api
- baseURL: https://api.entur.io/distance
  baseurl_source: contract
  description: The Netex API from Entur — 5 operation(s) for netex.
  name: Entur Netex API
  slug: entur-netex-api
- baseURL: https://api.entur.io/shared-mobility/v1
  baseurl_source: contract
  description: The Operator API from Entur — 1 operation(s) for operator.
  name: Entur Operator API
  slug: entur-operator-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Services related to order lines on order.
  name: Entur Order lines API
  slug: entur-order-lines-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Services for creating, updating, retrieving and deleting order notes.
  name: Entur Order Notes API
  slug: entur-order-notes-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Top level services for order
  name: Entur Orders API
  slug: entur-orders-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Discover, inspect and download generated data products
  name: Entur Outgoing Data Products API
  slug: entur-outgoing-data-products-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The parameter-usages API from Entur — 1 operation(s) for parameter-usages.
  name: Entur Parameter Usages API
  slug: entur-parameter-usages-api
- baseURL: https://api.entur.io/stop-places/v1/read
  baseurl_source: contract
  description: Find parking facilities associated with stop places, including capacity, pricing, and accessibility information.
  name: Entur Parking API
  slug: entur-parking-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Manage participant info for a participant
  name: Entur Participant Info API
  slug: entur-participantinfo-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Get all metadata for a certain participant.
  name: Entur Participant Metadata API
  slug: entur-participantmetadata-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Get all metadata for all registered participants.
  name: Entur Participant Metadata File API
  slug: entur-participantmetadatafile-api
- baseURL: https://api.entur.io/sales
  baseurl_source: contract
  description: Create, send, and query receipts
  name: Entur Partner Receipts API
  slug: entur-partner-receipts-api
- baseURL: https://api.entur.io/sales
  baseurl_source: contract
  description: Register and manage payment agreements for recurring billing.
  name: Entur Payment Agreements API
  slug: entur-payment-agreements-api
- baseURL: https://api.entur.io/sales
  baseurl_source: contract
  description: Create, update, deactivate and retrieve payments. Create, initiate, capture, cancel, and retrieve payment transactions
  name: Entur Payments API
  slug: entur-payments-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Services for generating and sending pdf tickets.
  name: Entur PDF Tickets API
  slug: entur-pdf-tickets-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The penalty Policy API from Entur — 2 operation(s) for penalty policy.
  name: Entur penalty Policy API
  slug: entur-penalty-policy-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The penalty-policy-possibilities API from Entur — 5 operation(s) for penalty-policy-possibilities.
  name: Entur Penalty Policy Possibilities API
  slug: entur-penalty-policy-possibilities-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The period-tickets API from Entur — 1 operation(s) for period-tickets.
  name: Entur Period Tickets API
  slug: entur-period-tickets-api
- baseURL: https://api.entur.io/geocoder
  baseurl_source: contract
  description: The Place API from Entur — 1 operation(s) for place.
  name: Entur Place API
  slug: entur-place-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The preassigned-products API from Entur — 7 operation(s) for preassigned-products.
  name: Entur Preassigned Products API
  slug: entur-preassigned-products-api
- baseURL: https://api.entur.io/customers/v2
  baseurl_source: contract
  description: Api for creating, fetching, modifying and deleting preferences a customer can have
  name: Entur Preferences admin API
  slug: entur-preferences-admin-api
- baseURL: https://api.entur.io/seating-manager
  baseurl_source: contract
  description: The preview-controller API from Entur — 5 operation(s) for preview-controller.
  name: Entur Preview Controller API
  slug: entur-preview-controller-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The pricing-parameter-set API from Entur — 1 operation(s) for pricing-parameter-set.
  name: Entur Pricing Parameter Set API
  slug: entur-pricing-parameter-set-api
- baseURL: https://api.entur.io/personalisation
  baseurl_source: contract
  description: Get all personal information stored about a customer.
  name: Entur Privacy API
  slug: entur-privacy-api
- baseURL: https://api.entur.io/omsa/v1
  baseurl_source: contract
  description: Process endpoints for creating and mutating packages, offers, and refunds.
  name: Entur Processes API
  slug: entur-processes-api
- baseURL: https://api.entur.io/seatingservices
  baseurl_source: contract
  description: The product-attribute-controller API from Entur — 2 operation(s) for product-attribute-controller.
  name: Entur Product Attribute Controller API
  slug: entur-product-attribute-controller-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The product-tree-explanations API from Entur — 2 operation(s) for product-tree-explanations.
  name: Entur Product Tree Explanations API
  slug: entur-product-tree-explanations-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The product-usages API from Entur — 1 operation(s) for product-usages.
  name: Entur Product Usages API
  slug: entur-product-usages-api
- baseURL: https://api.entur.io/customers/v2
  baseurl_source: contract
  description: API for managing profile connections. A profile connection is a connection between two customer profiles, |where one profile is the main profile and the other profile is the connected profile. The mai
  name: Entur Profile connections API
  slug: entur-profile-connections-api
- baseURL: https://api.entur.io/customers/v2
  baseurl_source: contract
  description: Api for creating, fetching, modifying and deleting customers and related information.
  name: Entur Profiles client API
  slug: entur-profiles-client-api
- baseURL: https://api.entur.io/personalisation
  baseurl_source: contract
  description: Get information about a program.
  name: Entur Programs API
  slug: entur-programs-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: A purchase window defines when a product can be purchased relative to the time of travel — for example up to 90 days before and at least one hour before departure, or only until the day before travel.
  name: Entur Purchase window API
  slug: entur-purchase-window-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The purchase-windows API from Entur — 4 operation(s) for purchase-windows.
  name: Entur Purchase Windows API
  slug: entur-purchase-windows-api
- baseURL: https://api.entur.io/shared-mobility/v1
  baseurl_source: contract
  description: The QR Code API from Entur — 1 operation(s) for qr code.
  name: Entur QR Code API
  slug: entur-qr-code-api
- baseURL: https://api.entur.io/stop-places/v1/read
  baseurl_source: contract
  description: Access detailed information about quays (platforms, boarding positions) and their relationship to stop places. Query by ID or retrieve version history.
  name: Entur Quays API
  slug: entur-quays-api
- baseURL: https://api.entur.io/timetable/v1/timetable-data
  baseurl_source: contract
  description: Give access to the original NeTEx datasets delivered by data providers
  name: Entur Raw Timetable Data API
  slug: entur-raw-timetable-data-api
- baseURL: https://api.entur.io/inventory
  baseurl_source: contract
  description: The readiness-controller API from Entur — 1 operation(s) for readiness-controller.
  name: Entur Readiness Controller API
  slug: entur-readiness-controller-api
- baseURL: https://api.entur.io/seating-manager
  baseurl_source: contract
  description: The rebooking-controller API from Entur — 5 operation(s) for rebooking-controller.
  name: Entur Rebooking Controller API
  slug: entur-rebooking-controller-api
- baseURL: https://api.entur.io/seating-manager
  baseurl_source: contract
  description: The rebooking-v-1-controller API from Entur — 2 operation(s) for rebooking-v-1-controller.
  name: Entur Rebooking V 1 Controller API
  slug: entur-rebooking-v-1-controller-api
- baseURL: https://api.entur.io/sales
  baseurl_source: contract
  description: Set up and manage stored payment methods.
  name: Entur Recurring Payments API
  slug: entur-recurring-payments-api
- baseURL: https://api.entur.io/sales
  baseurl_source: contract
  description: Check refundable options and perform refunds on customer orders.
  name: Entur Refund API
  slug: entur-refund-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The refunding API from Entur — 4 operation(s) for refunding.
  name: Entur Refunding API
  slug: entur-refunding-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The refunding-possibilities API from Entur — 4 operation(s) for refunding-possibilities.
  name: Entur Refunding Possibilities API
  slug: entur-refunding-possibilities-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The replacing API from Entur — 2 operation(s) for replacing.
  name: Entur Replacing API
  slug: entur-replacing-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: Api for getting tax and FIP reports
  name: Entur Reports API
  slug: entur-reports-api
- baseURL: https://api.entur.io/seating-manager
  baseurl_source: contract
  description: The reservation-controller API from Entur — 21 operation(s) for reservation-controller.
  name: Entur Reservation Controller API
  slug: entur-reservation-controller-api
- baseURL: https://api.entur.io/seatingservices
  baseurl_source: contract
  description: The reservation-controller-beta API from Entur — 7 operation(s) for reservation-controller-beta.
  name: Entur Reservation Controller Beta API
  slug: entur-reservation-controller-beta-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Services related to reservations on order.
  name: Entur Reservations API
  slug: entur-reservations-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Add regular products to order through offer.
  name: Entur Reserve Offers API
  slug: entur-reserve-offers-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Add external products to order.
  name: Entur Reserve Third Party Products API
  slug: entur-reserve-third-party-products-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The reserving API from Entur — 4 operation(s) for reserving.
  name: Entur Reserving API
  slug: entur-reserving-api
- baseURL: https://api.entur.io/geocoder
  baseurl_source: contract
  description: The Reverse API from Entur — 1 operation(s) for reverse.
  name: Entur Reverse API
  slug: entur-reverse-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The reverting API from Entur — 2 operation(s) for reverting.
  name: Entur Reverting API
  slug: entur-reverting-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The round-trips API from Entur — 4 operation(s) for round-trips.
  name: Entur Round Trips API
  slug: entur-round-trips-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The roundings API from Entur — 3 operation(s) for roundings.
  name: Entur Roundings API
  slug: entur-roundings-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The sale-discount-rights API from Entur — 6 operation(s) for sale-discount-rights.
  name: Entur Sale Discount Rights API
  slug: entur-sale-discount-rights-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: Fine-grained modification of sales packages. The client sends a full request body and has full control over the sales package content.
  name: Entur Sales package API
  slug: entur-sales-package-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: Assign the supplement products to sales packages without knowledge of the full sales package structure.
  name: Entur Sales package assignment API
  slug: entur-sales-package-assignment-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The sales-packages API from Entur — 9 operation(s) for sales-packages.
  name: Entur Sales Packages API
  slug: entur-sales-packages-api
- baseURL: https://api.entur.io/stop-places/v1/read
  baseurl_source: contract
  description: Retrieve scheduled stop points used in route planning and timetables, and their mappings to physical stop places.
  name: Entur Scheduled Stop Points API
  slug: entur-scheduled-stop-points-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: Endpoints that are available for generating offers by various means.
  name: Entur Search offers API
  slug: entur-search-offers-api
- baseURL: https://api.entur.io/seatingservices
  baseurl_source: contract
  description: The seat-capacity-controller API from Entur — 3 operation(s) for seat-capacity-controller.
  name: Entur Seat Capacity Controller API
  slug: entur-seat-capacity-controller-api
- baseURL: https://api.entur.io/seatingservices
  baseurl_source: contract
  description: The seat-capacity-controller-beta API from Entur — 2 operation(s) for seat-capacity-controller-beta.
  name: Entur Seat Capacity Controller Beta API
  slug: entur-seat-capacity-controller-beta-api
- baseURL: https://api.entur.io/seating-manager
  baseurl_source: contract
  description: The seat-display-controller API from Entur — 1 operation(s) for seat-display-controller.
  name: Entur Seat Display Controller API
  slug: entur-seat-display-controller-api
- baseURL: https://api.entur.io/seatingservices
  baseurl_source: contract
  description: The seat-type-controller API from Entur — 2 operation(s) for seat-type-controller.
  name: Entur Seat Type Controller API
  slug: entur-seat-type-controller-api
- baseURL: https://api.entur.io/seating-manager
  baseurl_source: contract
  description: The seating-offer-controller API from Entur — 9 operation(s) for seating-offer-controller.
  name: Entur Seating Offer Controller API
  slug: entur-seating-offer-controller-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The security-policy API from Entur — 4 operation(s) for security-policy.
  name: Entur Security Policy API
  slug: entur-security-policy-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The service-facility-sets API from Entur — 3 operation(s) for service-facility-sets.
  name: Entur Service Facility Sets API
  slug: entur-service-facility-sets-api
- baseURL: https://api.entur.io/shared-mobility/v1
  baseurl_source: contract
  description: The SharedMobilityInternal API from Entur — 2 operation(s) for sharedmobilityinternal.
  name: Entur Shared Mobility Internal API
  slug: entur-sharedmobilityinternal-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: Opprette og slette skyssrettigheter for elever.
  name: Entur Skoleskyss API
  slug: entur-skoleskyss-api
- baseURL: https://api.entur.io/seating-manager
  baseurl_source: contract
  description: The sorting-controller API from Entur — 1 operation(s) for sorting-controller.
  name: Entur Sorting Controller API
  slug: entur-sorting-controller-api
- baseURL: https://api.entur.io/stop-places/v1/read
  baseurl_source: contract
  description: Query and retrieve stop place information including stations, terminals, bus stops, and ferry ports. Includes filtering by transport mode, location, and other attributes.
  name: Entur Stop Places API
  slug: entur-stop-places-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: 'A supplement product can be purchased in addition to a preassigned fare product. Examples of supplement product types include: - Seat reservation - Bicycle - Animal - Meal - Wi-fi - Luggage - Parking'
  name: Entur Supplement product API
  slug: entur-supplement-product-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: This API is deprecated and will be removed in future releases. Please migrate to the new API version. New api will support all supplementProductTypeEnums according to the netex-standard
  name: Entur Supplement Products API
  slug: entur-supplement-products-api
- baseURL: https://api.entur.io/shared-mobility/v1
  baseurl_source: contract
  description: The Support API from Entur — 1 operation(s) for support.
  name: Entur Support API
  slug: entur-support-api
- baseURL: https://api.entur.io/seatingservices
  baseurl_source: contract
  description: The swagger-controller API from Entur — 1 operation(s) for swagger-controller.
  name: Entur Swagger Controller API
  slug: entur-swagger-controller-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The tariffs API from Entur — 3 operation(s) for tariffs.
  name: Entur Tariffs API
  slug: entur-tariffs-api
- baseURL: https://api.entur.io/customers/v2
  baseurl_source: contract
  description: Api for creating, fetching, modifying and deleting temporary customer profiles.
  name: Entur Temporary profiles client API
  slug: entur-temporary-profiles-client-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The text-in-language API from Entur — 1 operation(s) for text-in-language.
  name: Entur Text In Language API
  slug: entur-text-in-language-api
- baseURL: https://api.entur.io/sales
  baseurl_source: contract
  description: Get third party products for an order
  name: Entur Third Party Products by Order API
  slug: entur-third-party-products-by-order-api
- baseURL: https://api.entur.io/seating-manager
  baseurl_source: contract
  description: The third-party-reservation-controller API from Entur — 1 operation(s) for third-party-reservation-controller.
  name: Entur Third Party Reservation Controller API
  slug: entur-third-party-reservation-controller-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Services regarding ticket distribution group level.
  name: Entur Ticket Distribution Groups API
  slug: entur-ticket-distribution-groups-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Services regarding ticket distribution level.
  name: Entur Ticket Distributions API
  slug: entur-ticket-distributions-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: List generated ticket right holders
  name: Entur Ticket right holders API
  slug: entur-ticket-right-holders-api
- baseURL: https://api.entur.io
  baseurl_source: contract
  description: List generated ticket rights
  name: Entur Ticket rights API
  slug: entur-ticket-rights-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The timebands API from Entur — 2 operation(s) for timebands.
  name: Entur Timebands API
  slug: entur-timebands-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Status of a timetable data delivery
  name: Entur Timetable Delivery Status API
  slug: entur-timetable-delivery-status-api
- baseURL: https://api.entur.io/timetable-public/v1
  baseurl_source: contract
  description: Status of the latest import dates for timetable datasets by codespace
  name: Entur Timetable Import Info API
  slug: entur-timetable-import-info-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The transferabilities API from Entur — 2 operation(s) for transferabilities.
  name: Entur Transferabilities API
  slug: entur-transferabilities-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The transferability-possibilities API from Entur — 5 operation(s) for transferability-possibilities.
  name: Entur Transferability Possibilities API
  slug: entur-transferability-possibilities-api
- baseURL: https://api.entur.io/customers/v2
  baseurl_source: contract
  description: API for retrieving contact info for all travellers on a given journey. Given a serviceJourneyId or, preferably, an originalServiceJourneyId, returns contact info for the travellers on this journey
  name: Entur Traveller information API
  slug: entur-traveller-information-api
- baseURL: https://api.entur.io/cleos-reporting
  baseurl_source: declared
  description: Services related to travellers on order.
  name: Entur Travellers API
  slug: entur-travellers-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The type-of-concession API from Entur — 4 operation(s) for type-of-concession.
  name: Entur Type Of Concession API
  slug: entur-type-of-concession-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The type-of-fare-products API from Entur — 4 operation(s) for type-of-fare-products.
  name: Entur Type Of Fare Products API
  slug: entur-type-of-fare-products-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The type-of-responsibility-role API from Entur — 2 operation(s) for type-of-responsibility-role.
  name: Entur Type Of Responsibility Role API
  slug: entur-type-of-responsibility-role-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The type-of-usage-parameters API from Entur — 3 operation(s) for type-of-usage-parameters.
  name: Entur Type Of Usage Parameters API
  slug: entur-type-of-usage-parameters-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: Manage UsageValidityPeriod instances. Defines how long a product is valid after purchase or activation (e.g., single trip, 60 minutes, 30 days).
  name: Entur Usage Validity Period API
  slug: entur-usage-validity-period-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The usage-validity-periods API from Entur — 5 operation(s) for usage-validity-periods.
  name: Entur Usage Validity Periods API
  slug: entur-usage-validity-periods-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The user-profiles API from Entur — 4 operation(s) for user-profiles.
  name: Entur User Profiles API
  slug: entur-user-profiles-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The uvp-for-number-of-zones API from Entur — 4 operation(s) for uvp-for-number-of-zones.
  name: Entur Uvp For Number Of Zones API
  slug: entur-uvp-for-number-of-zones-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The valid-betweens API from Entur — 6 operation(s) for valid-betweens.
  name: Entur Valid Betweens API
  slug: entur-valid-betweens-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The validable-elements API from Entur — 6 operation(s) for validable-elements.
  name: Entur Validable Elements API
  slug: entur-validable-elements-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The validable-elements-usages API from Entur — 1 operation(s) for validable-elements-usages.
  name: Entur Validable Elements Usages API
  slug: entur-validable-elements-usages-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The vat-register API from Entur — 2 operation(s) for vat-register.
  name: Entur Vat Register API
  slug: entur-vat-register-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: Version management endpoints
  name: Entur Version API
  slug: entur-version-api
- baseURL: https://api.entur.io/products
  baseurl_source: contract
  description: The versions API from Entur — 5 operation(s) for versions.
  name: Entur Versions API
  slug: entur-versions-api
artifact_total: 395
asyncapis:
- description: ''
  name: Entur Webhooks
  slug: entur-webhooks
common:
- group: other
  href: https://artifacts.apis.io/entur/capabilities/entur-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/entur-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/entur/agentic-access/entur-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/entur-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/entur/rate-limits/entur-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/entur-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/entur/rules/entur-rules.yml
  title: ''
  type: Spectral
  url: rules/entur-rules.yml
- group: design
  href: https://artifacts.apis.io/entur/rules/entur-api-guidelines-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/entur-api-guidelines-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/entur/json-ld/entur-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/entur-context.jsonld
- group: design
  href: https://artifacts.apis.io/entur/vocabulary/entur-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/entur-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/entur/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/entur/asyncapi/entur-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/entur-webhooks.yml
- group: design
  href: https://artifacts.apis.io/entur/data-model/entur-data-model.yml
  title: ''
  type: DataModel
  url: data-model/entur-data-model.yml
- group: design
  href: https://artifacts.apis.io/entur/conventions/entur-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/entur-conventions.yml
- group: design
  href: https://artifacts.apis.io/entur/conventions/entur-conventions.yml
  title: ''
  type: Conventions
  url: conventions/entur-conventions.yml
- group: start
  href: https://artifacts.apis.io/entur/sandbox/entur-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/entur-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/entur/security/entur-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/entur-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/entur/lifecycle/entur-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/entur-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/entur/lifecycle/entur-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/entur-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/entur/errors/entur-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/entur-problem-types.yml
- group: design
  href: https://artifacts.apis.io/entur/conformance/entur-conformance.yml
  title: ''
  type: Conformance
  url: conformance/entur-conformance.yml
- group: other
  href: https://artifacts.apis.io/entur/overlays/entur-clearing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/entur-clearing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/entur/llms/entur-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entur-llms.txt
- group: build
  href: https://artifacts.apis.io/entur/mcp/entur-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/entur-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/entur/mcp/entur-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/entur-mcp.yml
- group: auth
  href: https://artifacts.apis.io/entur/well-known/entur-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/entur-security.txt
- group: auth
  href: https://artifacts.apis.io/entur/well-known/entur-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/entur-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/entur/well-known/entur-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/entur-well-known.yml
- group: other
  href: https://artifacts.apis.io/entur/hosts/entur-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entur-hosts.yml
- group: other
  href: https://artifacts.apis.io/entur/vendors/entur-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entur-vendors.yml
- group: build
  href: https://artifacts.apis.io/entur/packages/entur-packages.yml
  title: ''
  type: SDKs
  url: packages/entur-packages.yml
- group: build
  href: https://artifacts.apis.io/entur/packages/entur-packages.yml
  title: ''
  type: Packages
  url: packages/entur-packages.yml
- group: auth
  href: https://artifacts.apis.io/entur/scopes/entur-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/entur-scopes.yml
- group: auth
  href: https://artifacts.apis.io/entur/authentication/entur-authentication.yml
  title: ''
  type: Authentication
  url: authentication/entur-authentication.yml
- group: auth
  href: https://artifacts.apis.io/entur/security/entur-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/entur-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/entur/security/entur-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entur-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entur.no/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/entur/api-guidelines/blob/f92bec1065e08092b8c5ee62677ff9345ed1a174/.spectral.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.entur.no/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.entur.no/guides
- group: docs
  title: ''
  type: APIReference
  url: https://developer.entur.no/apis/open
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.entur.no/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://developer.entur.no/docs/authentication
- group: other
  title: ''
  type: OpenData
  url: https://developer.entur.no/open-data
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/entur
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.entur.no/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://om.entur.no/personvern
- group: operate
  title: ''
  type: Support
  url: https://om.entur.no/kontakt-oss
- group: company
  title: ''
  type: Blog
  url: https://om.entur.no/aktuelle-saker
- group: company
  title: ''
  type: About
  url: https://om.entur.no/om-entur
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/entur-as/
- group: commercial
  href: https://artifacts.apis.io/entur/terms/entur-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/entur-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/entur/privacy/entur-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/entur-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/entur/eligibility/entur-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/entur-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/entur/data-license/entur-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/entur-data-license.yml
created: '2026-10-09'
description: Entur AS is a Norwegian state-owned technology company ("et statlig eid teknologiselskap") that works to make it easier to choose public transport across Norway. It runs the national journey planner at entur.no and its app, sells tickets, and operates the national data platform for public transport. Through Entur for Developers it publishes open services (journey planner, geocoder, real-time vehicle and mobility data) and open data for free, plus partner services that require authentication.
image: https://entur.no/static/favicon/apple-touch-icon.png
json_schemas:
- name: AddSupplementProductsRequest
  property_count: 2
  slug: entur-add-supplement-products-request
- name: AmountOfPriceUnitProduct
  property_count: 31
  slug: entur-amount-of-price-unit-product
- name: Asset
  property_count: 14
  slug: entur-asset
- name: AvailabilityCondition
  property_count: 17
  slug: entur-availability-condition
- name: AvailableElementWithCompartmentsResponse
  property_count: 3
  slug: entur-available-element-with-compartments-response
- name: Booking
  property_count: 12
  slug: entur-booking-response
- name: BoxedUnit
  property_count: 0
  slug: entur-boxed-unit
- name: CappedDiscountRight
  property_count: 31
  slug: entur-capped-discount-right
- name: ChangeOption
  property_count: 2
  slug: entur-change-option
- name: ChangeOrderLinesRequest
  property_count: 3
  slug: entur-change-order-lines-request
- name: ChargingMomentInsert
  property_count: 7
  slug: entur-charging-moment-insert
- name: ChargingMoment
  property_count: 12
  slug: entur-charging-moment
- name: ChargingPolicy
  property_count: 15
  slug: entur-charging-policy
- name: collectionInfo
  property_count: 13
  slug: entur-collection-info
- name: CompanionProfile
  property_count: 25
  slug: entur-companion-profile
- name: CompensationOperationRequest
  property_count: 3
  slug: entur-compensation-operation-request
- name: CompensationRequest
  property_count: 1
  slug: entur-compensation-request
- name: ConsentBaseRequest
  property_count: 7
  slug: entur-consent-base-request
- name: ConsentBaseResponse
  property_count: 10
  slug: entur-consent-base-response
- name: ConsentCrmResponse
  property_count: 15
  slug: entur-consent-crm-response
- name: ContractResponse
  property_count: 21
  slug: entur-contract-response
- name: CoordinateDistanceResponse
  property_count: 5
  slug: entur-coordinate-distance-response
- name: Count
  property_count: 1
  slug: entur-count
- name: Credit
  property_count: 10
  slug: entur-credit-response
- name: CurrentLevelSummaryQuery
  property_count: 5
  slug: entur-current-level-summary-query
- name: CurrentLevelSummary
  property_count: 7
  slug: entur-current-level-summary
- name: customerInput
  property_count: 14
  slug: entur-customer-input
- name: CustomerMembership
  property_count: 4
  slug: entur-customer-membership
- name: CustomerPostRequest
  property_count: 22
  slug: entur-customer-post-request
- name: CustomerPutRequest
  property_count: 20
  slug: entur-customer-put-request
- name: CustomerResponse
  property_count: 44
  slug: entur-customer-response
- name: DatedServiceJourneyResponse
  property_count: 1
  slug: entur-dated-service-journey-response
- name: DayType
  property_count: 15
  slug: entur-day-type
- name: DeleteSkoleskyssResponse
  property_count: 3
  slug: entur-delete-skoleskyss-response
- name: DistanceCalculationResponse
  property_count: 5
  slug: entur-distance-calculation-response
- name: DistanceMatrixElementInsert
  property_count: 21
  slug: entur-distance-matrix-element-insert
- name: DistanceMatrixElement
  property_count: 26
  slug: entur-distance-matrix-element
- name: DryRunRefundResponse
  property_count: 4
  slug: entur-dry-run-refund-response
- name: EcardOwnershipResponse
  property_count: 13
  slug: entur-ecard-ownership-response
- name: ElementUsages
  property_count: 1
  slug: entur-element-usages
- name: EmployeeResponse
  property_count: 43
  slug: entur-employee-response
- name: EmploymentEndCause
  property_count: 2
  slug: entur-employment-end-cause
- name: EmploymentType
  property_count: 2
  slug: entur-employment-type
- name: EntitlementGiven
  property_count: 15
  slug: entur-entitlement-given
- name: EntitlementProduct
  property_count: 18
  slug: entur-entitlement-product
- name: EntitlementRequiredListResponse
  property_count: 4
  slug: entur-entitlement-required-list-response
- name: EntitlementRequiredRequest
  property_count: 3
  slug: entur-entitlement-required-request
- name: EntitlementRequired
  property_count: 4
  slug: entur-entitlement-required
- name: EntitlementResponse
  property_count: 16
  slug: entur-entitlement-response
- name: Exchanging
  property_count: 31
  slug: entur-exchanging
- name: extendExpiryTimeInput
  property_count: 3
  slug: entur-extend-expiry-time-input
- name: FamilyRelation
  property_count: 2
  slug: entur-family-relation
- name: FareDayType
  property_count: 15
  slug: entur-fare-day-type
- name: FarePriceUpdate
  property_count: 2
  slug: entur-fare-price-update
- name: FareQuotaFactor
  property_count: 17
  slug: entur-fare-quota-factor
- name: FareSection
  property_count: 12
  slug: entur-fare-section
- name: FareTableInsert
  property_count: 12
  slug: entur-fare-table-insert
- name: FareTablePageWrapper
  property_count: 4
  slug: entur-fare-table-page-wrapper
- name: FareTableRequest
  property_count: 7
  slug: entur-fare-table-request
- name: FareTableResponse
  property_count: 10
  slug: entur-fare-table-response
- name: FareTable
  property_count: 17
  slug: entur-fare-table
- name: FareZoneDistanceRequest
  property_count: 6
  slug: entur-fare-zone-distance-request
- name: FareZoneDistanceResponse
  property_count: 6
  slug: entur-fare-zone-distance-response
- name: FareZone
  property_count: 42
  slug: entur-fare-zone
- name: FareZonesInFrame_RelStructure
  property_count: 2
  slug: entur-fare-zones-in-frame-rel-structure
- name: FeeRequest
  property_count: 7
  slug: entur-fee-request
- name: FrequencyOfUse
  property_count: 15
  slug: entur-frequency-of-use
- name: GenericParameterAssignment
  property_count: 33
  slug: entur-generic-parameter-assignment
- name: GeographicalStructureFactor
  property_count: 13
  slug: entur-geographical-structure-factor
- name: GivenConsentBulkUpdateRequest
  property_count: 12
  slug: entur-given-consent-bulk-update-request
- name: GivenConsentRequest
  property_count: 12
  slug: entur-given-consent-request
- name: GivenConsentResponse
  property_count: 18
  slug: entur-given-consent-response
- name: ImportedEmployeeMergePatchRequest
  property_count: 22
  slug: entur-imported-employee-merge-patch-request
- name: ImportedEmployeeRequest
  property_count: 33
  slug: entur-imported-employee-request
- name: ImportedEmployeeResponse
  property_count: 37
  slug: entur-imported-employee-response
- name: jwkPublic
  property_count: 7
  slug: entur-jwk-public
- name: MapStringObject
  property_count: 2
  slug: entur-map-string-object
- name: MapStringString
  property_count: 2
  slug: entur-map-string-string
- name: MininmalVersionInfo
  property_count: 9
  slug: entur-mininmal-version-info
- name: MultiStockResponse
  property_count: 4
  slug: entur-multi-stock-response
- name: NetexImport
  property_count: 2
  slug: entur-netex-import
- name: Notification
  property_count: 2
  slug: entur-notification
- name: OneStopBookingEvent
  property_count: 4
  slug: entur-one-stop-booking-event
- name: OneStopBooking
  property_count: 9
  slug: entur-one-stop-booking
- name: OrderCreateRequest
  property_count: 5
  slug: entur-order-create-request
- name: OrderLineIdsAndReservationIds
  property_count: 4
  slug: entur-order-line-ids-and-reservation-ids
- name: OrderLineRequest
  property_count: 18
  slug: entur-order-line-request
- name: OrderLine
  property_count: 25
  slug: entur-order-line
- name: OrderNoteRequest
  property_count: 6
  slug: entur-order-note-request
- name: OrderNoteResponse
  property_count: 9
  slug: entur-order-note-response
- name: OrderRequest
  property_count: 4
  slug: entur-order-request
- name: Order
  property_count: 22
  slug: entur-order
- name: PageCompanyResponse
  property_count: 3
  slug: entur-page-company-response
- name: PageFamilyMemberResponse
  property_count: 3
  slug: entur-page-family-member-response
- name: PageOfOrderNoteResponse
  property_count: 3
  slug: entur-page-of-order-note-response
- name: PageOfWebhookConfiguration
  property_count: 3
  slug: entur-page-of-webhook-configuration
- name: PageTicketTypeResponse
  property_count: 3
  slug: entur-page-ticket-type-response
- name: PartnerDatasetDownloadJobDto
  property_count: 10
  slug: entur-partner-dataset-download-job-dto
- name: PartnerDatasetRpt
  property_count: 19
  slug: entur-partner-dataset-rpt
- name: PartnerSettlementImportDto
  property_count: 11
  slug: entur-partner-settlement-import-dto
- name: PartnerSettlementImportResponseDto
  property_count: 10
  slug: entur-partner-settlement-import-response-dto
- name: PayType
  property_count: 2
  slug: entur-pay-type
- name: Payment
  property_count: 12
  slug: entur-payment-response
- name: PointPeriod
  property_count: 4
  slug: entur-point-period
- name: PostSkoleskyssRequest
  property_count: 7
  slug: entur-post-skoleskyss-request
- name: PostSkoleskyssResponse
  property_count: 3
  slug: entur-post-skoleskyss-response
- name: Product
  property_count: 4
  slug: entur-product
- name: Program
  property_count: 12
  slug: entur-program
- name: PurchaseWindowListResponse
  property_count: 4
  slug: entur-purchase-window-list-response
- name: PurchaseWindowRequest
  property_count: 12
  slug: entur-purchase-window-request
- name: PurchaseWindowResponse
  property_count: 15
  slug: entur-purchase-window-response
- name: QuotaConfigurationResponseV1
  property_count: 9
  slug: entur-quota-configuration-response-v1
- name: QuotaConfiguration
  property_count: 8
  slug: entur-quota-configuration
- name: QuotaRequestV1
  property_count: 8
  slug: entur-quota-request-v1
- name: QuotaResponseV1
  property_count: 9
  slug: entur-quota-response-v1
- name: RailcarResponseBeta
  property_count: 0
  slug: entur-railcar-response-beta
- name: RailcarResponseV1
  property_count: 0
  slug: entur-railcar-response-v1
- name: RebookedReservationResponse
  property_count: 17
  slug: entur-rebooked-reservation-response
- name: RebookedReservationResponseV1
  property_count: 18
  slug: entur-rebooked-reservation-response-v1
- name: ReceiptTypeResponse
  property_count: 1
  slug: entur-receipt-type-response
- name: RefundOptionResponse
  property_count: 3
  slug: entur-refund-option-response
- name: RefundRequest
  property_count: 3
  slug: entur-refund-request
- name: RefundResponse
  property_count: 5
  slug: entur-refund-response
- name: ReservationLineResponse
  property_count: 8
  slug: entur-reservation-line-response
- name: ReservationResponse
  property_count: 16
  slug: entur-reservation-response
- name: ReservationResponseV1
  property_count: 9
  slug: entur-reservation-response-v1
- name: ReserveOffersRequest
  property_count: 2
  slug: entur-reserve-offers-request
- name: ReserveSpecificSeatsRequest
  property_count: 1
  slug: entur-reserve-specific-seats-request
- name: ReserveThirdPartyProductsRequest
  property_count: 2
  slug: entur-reserve-third-party-products-request
- name: ReserveThirdPartyProductsResponse
  property_count: 2
  slug: entur-reserve-third-party-products-response
- name: Result
  property_count: 4
  slug: entur-result
- name: SaleDiscountRight
  property_count: 30
  slug: entur-sale-discount-right
- name: SalesOfferPackageAssignmentRequest
  property_count: 3
  slug: entur-sales-offer-package-assignment-request
- name: SalesOfferPackagePublicationResponse
  property_count: 7
  slug: entur-sales-offer-package-publication-response
- name: SalesOfferPackageResponse
  property_count: 10
  slug: entur-sales-offer-package-response
- name: SearchAuthorityRequest
  property_count: 3
  slug: entur-search-authority-request
- name: SearchGeoLocationRequest
  property_count: 9
  slug: entur-search-geo-location-request
- name: searchOfferInput
  property_count: 9
  slug: entur-search-offer-input
- name: SearchResponse
  property_count: 6
  slug: entur-search-response
- name: SearchTripPatternRequest
  property_count: 5
  slug: entur-search-trip-pattern-request
- name: SeatingOfferDebugResponse
  property_count: 18
  slug: entur-seating-offer-debug-response
- name: SeatingOfferResponse
  property_count: 15
  slug: entur-seating-offer-response
- name: SeatsAvailabilitiesResponseV1
  property_count: 3
  slug: entur-seats-availabilities-response-v1
- name: SeatsOccupancyResponseV1
  property_count: 1
  slug: entur-seats-occupancy-response-v1
- name: SeatsReservationsResponseV1
  property_count: 3
  slug: entur-seats-reservations-response-v1
- name: SendReceiptRequest
  property_count: 6
  slug: entur-send-receipt-request
- name: SeqCancelSeatRequest
  property_count: 2
  slug: entur-seq-cancel-seat-request
- name: SeqCompanionForSeatResponse
  property_count: 2
  slug: entur-seq-companion-for-seat-response
- name: SeqJourneyQuery
  property_count: 2
  slug: entur-seq-journey-query
- name: SeqProductAttributeRequest
  property_count: 2
  slug: entur-seq-product-attribute-request
- name: SeqRailcarResponseBeta
  property_count: 2
  slug: entur-seq-railcar-response-beta
- name: SeqRailcarResponseV1
  property_count: 2
  slug: entur-seq-railcar-response-v1
- name: SeqRailcarTypeInfoResponseBeta
  property_count: 2
  slug: entur-seq-railcar-type-info-response-beta
- name: SeqRailcarTypeInfoResponseV1
  property_count: 2
  slug: entur-seq-railcar-type-info-response-v1
- name: SeqRailcarTypeResponseBeta
  property_count: 2
  slug: entur-seq-railcar-type-response-beta
- name: SeqRailcarTypeResponseV1
  property_count: 2
  slug: entur-seq-railcar-type-response-v1
- name: SetString
  property_count: 2
  slug: entur-set-string
- name: subscriber
  property_count: 3
  slug: entur-subscriber
- name: SupplementProductRequest
  property_count: 16
  slug: entur-supplement-product-request
- name: SupplementProductResponse
  property_count: 20
  slug: entur-supplement-product-response
- name: SupplementProduct
  property_count: 31
  slug: entur-supplement-product
- name: SupportRequest
  property_count: 7
  slug: entur-support-request
- name: TariffZone
  property_count: 34
  slug: entur-tariff-zone
- name: TemporaryCustomerPostRequest
  property_count: 13
  slug: entur-temporary-customer-post-request
- name: TemporaryCustomerResponse
  property_count: 31
  slug: entur-temporary-customer-response
- name: TerminalRequest
  property_count: 9
  slug: entur-terminal-request
- name: TotalMaterialCompositionCapacityResponseV1
  property_count: 4
  slug: entur-total-material-composition-capacity-response-v1
- name: TransactionByOrder
  property_count: 13
  slug: entur-transaction-by-order
- name: TransactionImportRequest
  property_count: 9
  slug: entur-transaction-import-request
- name: TransactionRequest
  property_count: 10
  slug: entur-transaction-request
- name: Transaction
  property_count: 17
  slug: entur-transaction-response
- name: UpdateDatedServiceJourneyRequest
  property_count: 1
  slug: entur-update-dated-service-journey-request
- name: updateTravellerInput
  property_count: 6
  slug: entur-update-traveller-input
- name: UploadResult
  property_count: 1
  slug: entur-upload-result
- name: UserReceiptResponse
  property_count: 1
  slug: entur-user-receipt-response
- name: VersionRequest
  property_count: 4
  slug: entur-version-request
- name: VersionResponse
  property_count: 8
  slug: entur-version-response
- name: WebhookConfigurationRequest
  property_count: 2
  slug: entur-webhook-configuration-request
- name: WebhookConfigurationResponse
  property_count: 5
  slug: entur-webhook-configuration-response
- name: ZonalStopPlaceDistanceRequest
  property_count: 5
  slug: entur-zonal-stop-place-distance-request
jsonld:
- class_count: 120
  name: Entur Context
  property_count: 304
  slug: entur-context
layout: provider
mcp_servers:
- description: Entur publishes, in its own GitHub org, a Java/Spring AI MCP server described as a "poc mcp using journey-planner and geocoder apis". It wraps the Journey Planner v3 (OpenTripPlanner transmodel GraphQ
  name: Entur OpenTripPlanner MCP (proof of concept)
  slug: entur-opentripplanner-mcp-proof-of-concept
modified: '2026-10-09'
name: Entur
nav: Providers
network: true
overview: 'Entur publishes 37 API contracts, indexed on the [APIs.io](https://apis.io/) network as 199 APIs, including Admin/bucket Invalidation API, Admin/cache API, Amount Of Price Unit Products API, and 196 more. Tagged areas include Company, Public Transport, Journey Planning, Mobility, and Open Data.


  The Entur catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Entur''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 45 more developer resources.'
plans:
- name: Entur Plans Pricing
  plan_count: 0
  slug: entur-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 9
  name: Entur Rate Limits
  slug: entur-rate-limits
rules:
- authorship: provider
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Entur — api guidelines rules
  rule_count: 48
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 14
  slug: entur-api-guidelines-spectral-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Entur API Rules
  rule_count: 13
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 5
  slug: entur-rules
scopes:
- name: Entur Scopes
  scope_count: 1
  slug: entur-scopes
  summary_line: 1 scope · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 71.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.04
      facet: regulatory
      mean: 13.3
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 64.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.11
  coverage:
    artifact_dirs: 41
    catalog_earned: 91.3
    catalog_earned_first_party: 30.0
    catalog_gap: 23.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 76.5
    contract_quality: 77.0
    developer_ergonomics: 73.2
    discoverability: 80.0
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 95.4
      derived: 0
      marker_coverage: 0.0
      total: 196
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 40.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/entur/entur-2026-10-11T104224.png
security:
- kind: authentication
  name: Entur Authentication
  slug: entur-authentication
  summary_line: apiKey/http/oauth2 · 6 schemes
- kind: domain-security
  name: Entur Domain Security
  slug: entur-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Entur Vulnerability Disclosure
  slug: entur-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: entur-geocode-locations
  slug: entur-geocode-locations
- name: entur-look-up-stop-places
  slug: entur-look-up-stop-places
- name: entur-purchase-travel-sales-v2
  slug: entur-purchase-travel-sales-v2
- name: entur-shared-mobility-bookings
  slug: entur-shared-mobility-bookings
slug: entur
tags:
- Company
- Public Transport
- Journey Planning
- Mobility
- Open Data
- Norway
- Transit
- GraphQL
website: https://entur.no/
---
