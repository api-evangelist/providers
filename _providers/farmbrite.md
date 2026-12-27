---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 78
  human_in_the_loop: 0
  name: Farmbrite Agentic Access
  operation_count: 138
  slug: farmbrite-agentic-access
  summary_line: 138 operations · 78 acting
api_count: 1
apis:
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: Livestock (animals) are the basic object that is used to store animal records. A livestock record can represent either a single animal (most common and default) or a set of animals (like a flock of ch
  name: Farmbrite Animals & Livestock API
  slug: farmbrite-animals-livestock-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: 'Feedings are embedded resources that are used by a variety of core resources. You can access feedings for resources: - Livestock `/animals` - Livestock Groups `/livestock_groups` To create or access f'
  name: Farmbrite Animals & Livestock > Feedings API
  slug: farmbrite-animals-livestock-feedings-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: 'Grazing records track the grazing history of animals or livestock groups. You can access grazings for resources: - Livestock `/animals` - Livestock Groups `/livestock_groups` To move an animal or live'
  name: Farmbrite Animals & Livestock > Grazings / Movements API
  slug: farmbrite-animals-livestock-grazings-movements-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: Livestock groups are a collection of animals, either based on dynamic filters (smart groups), manually added animals (basic groups) or a set of animals (like a flock of chickens). Livestock groups are
  name: Farmbrite Animals & Livestock > Livestock Groups API
  slug: farmbrite-animals-livestock-livestock-groups-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: The Animals & Livestock > Measurements API from Farmbrite — 2 operation(s) for animals & livestock > measurements.
  name: Farmbrite Animals & Livestock > Measurements API
  slug: farmbrite-animals-livestock-measurements-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: The Animals & Livestock > Set Logs API from Farmbrite — 1 operation(s) for animals & livestock > set logs.
  name: Farmbrite Animals & Livestock > Set Logs API
  slug: farmbrite-animals-livestock-set-logs-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: Climate Gauges are used to track the location of climate and enviromental data recorded (Climate Logs). Each gauage can represent a physical or logcial area of your propery where you want to track cli
  name: Farmbrite Climate > Gauges API
  slug: farmbrite-climate-gauges-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: Climate Logs allow you to capture climate and enviromental data about areas of your farm. Each Climate Log can be associated with a Gauge ID the record the specific location of the measurement.
  name: Farmbrite Climate > Logs API
  slug: farmbrite-climate-logs-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: A contact is any person or company that you want to track in the system. They can be linked to various other resources like livestock and orders.
  name: Farmbrite Contacts API
  slug: farmbrite-contacts-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: Plant types represent the basic details of your crops, including the type of plant, variety and default configuration details for plantings that you create from this type of plant through the Farmbrit
  name: Farmbrite Crops & Plantings API
  slug: farmbrite-crops-plantings-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: 'Plantings store all the details about your plantings, including the plant type, the grow location, spacing, harvest details and more. You can access plantings directly by using the planting ID or you '
  name: Farmbrite Crops & Plantings > Crop Plantings API
  slug: farmbrite-crops-plantings-crop-plantings-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: The Files API from Farmbrite — 1 operation(s) for files.
  name: Farmbrite Files API
  slug: farmbrite-files-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: 'Harvests/yields are embedded resources that are used by a variety of different core resources. Specifically you can access treatments for resources: - Livestock `/animals` - Plantings `/crops` To crea'
  name: Farmbrite Harvests API
  slug: farmbrite-harvests-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: Inventory types are the base objects for tracking inventory. They store the primary record that all inventory history, location details and tracking are associated with.
  name: Farmbrite Inventory API
  slug: farmbrite-inventory-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: Places represent polygon shapes that are included on your farm map. They can be used to document grow locations, buildings, irrigation, animal enclosures, property boundaries or any other area you wan
  name: Farmbrite Mapped Places API
  slug: farmbrite-mapped-places-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: 'Notes are embedded resources that are used by a variety of core resources. Specifically you can access notes for resources: - Livestock `/animals` - Livestock Groups (Create Only) `/livestock_groups` '
  name: Farmbrite Notes API
  slug: farmbrite-notes-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: 'Nutrients are embedded resources that are used by a variety of different core resources. Specifically, you can access treatments for resources: - Grow Locations `/plots` - Plantings `/crops` Nutrient '
  name: Farmbrite Nutrients API
  slug: farmbrite-nutrients-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: 'Photos are embedded resources that are used by a variety of different core resources. Specifically you can access photos for resources: - Livestock `/animals` - Grow Locations `/plots` - Plant Types `'
  name: Farmbrite Photos API
  slug: farmbrite-photos-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: A grow location represents where you plan to grow crops (field, greenhouse, etc) or graze animals (pasture or paddock).
  name: Farmbrite Plots & Grow Locations API
  slug: farmbrite-plots-grow-locations-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: Products represent anything that you want to sell either directly to consumers through Farmbrite's online shop or manually through Farmbrite's order management system. Products keep track of their own
  name: Farmbrite Products API
  slug: farmbrite-products-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: 'Orders are a purchase, or a request for purchase of any products. They can be used to track future orders that need to be fulfilled or report on orders from your online shop. Additionally you can use '
  name: Farmbrite Products > Orders API
  slug: farmbrite-products-orders-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: Order Items keep track of the details of the order, eg; what products are included. Every order should have order items attached to it. Order items represent the products, amounts and prices for items
  name: Farmbrite Products > Orders > Order Items API
  slug: farmbrite-products-orders-order-items-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: Schedule items are calendar events. These could be reminders for future appointments or activities that need to be done. They are similar to tasks, but have slightly different properties and are not u
  name: Farmbrite Schedule API
  slug: farmbrite-schedule-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: Tasks are used to track things in Farmbrite that need to be done on your farm They can be assigned to different users in your account and can be associated to different resources (using the `reference
  name: Farmbrite Tasks API
  slug: farmbrite-tasks-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: Equipment records can be used to keep track of any type of tool, machinery, utility location (wash station) or equipment that you want to store notes, photos, files and track maintenance and service r
  name: Farmbrite Tools & Equipment API
  slug: farmbrite-tools-equipment-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: Equipment services are used to track maintenance that is performed on an equipment record. This could be anything from an oil change for a tractor to cleaning and sanitization for a washing station.
  name: Farmbrite Tools & Equipment > Services & Maintenance API
  slug: farmbrite-tools-equipment-services-maintenance-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: Transactions are basic financial accounting records used to track and report on the profitability of your operation. They can be associated with various resources in orders to see the ROI return in in
  name: Farmbrite Transactions API
  slug: farmbrite-transactions-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: 'Treatments are embedded resources that are used by a variety of core resources. Specifically, you can access treatments for resources: - Livestock `/animals` - Livestock Groups (Create Only) `/livesto'
  name: Farmbrite Treatments API
  slug: farmbrite-treatments-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: A warehouse represents any storage location you want to keep track of inventory. This can be a silo, garage, barn, walk-in cooler, warehouse or other similar storage location.
  name: Farmbrite Warehouses API
  slug: farmbrite-warehouses-api
- baseURL: https://api.farmbrite.com/v1
  baseurl_source: declared
  description: A warehouse bin is an optional property of a warehouse. You can think of a bin as a dedicated storage location *within* a storage location (warehouse) where you want to explicitly track inventory deta
  name: Farmbrite Warehouses > Bins API
  slug: farmbrite-warehouses-bins-api
artifact_total: 35
common:
- group: other
  href: https://artifacts.apis.io/farmbrite/capabilities/farmbrite-capability-edges.yml
  title: Farmbrite Business Capability Map
  type: CapabilityMap
  url: capabilities/farmbrite-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/farmbrite/agentic-access/farmbrite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/farmbrite-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/farmbrite/plans/farmbrite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/farmbrite-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/farmbrite/rules/farmbrite-rules.yml
  title: ''
  type: Spectral
  url: rules/farmbrite-rules.yml
- group: design
  href: https://artifacts.apis.io/farmbrite/vocabulary/farmbrite-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/farmbrite-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/farmbrite/conformance/farmbrite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/farmbrite-conformance.yml
- group: agent
  href: https://artifacts.apis.io/farmbrite/llms/farmbrite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/farmbrite-llms.txt
- group: agent
  href: https://artifacts.apis.io/farmbrite/well-known/farmbrite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/farmbrite-well-known.yml
- group: other
  href: https://artifacts.apis.io/farmbrite/hosts/farmbrite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farmbrite-hosts.yml
- group: other
  href: https://artifacts.apis.io/farmbrite/vendors/farmbrite-vendors.yml
  title: ''
  type: Vendors
  url: vendors/farmbrite-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://farmbrite.statuspage.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.farmbrite.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.farmbrite.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.farmbrite.com/signin
- group: company
  title: ''
  type: Blog
  url: https://www.farmbrite.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.farmbrite.com/help/getting-started-guides
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/farmbrite
- group: auth
  href: https://artifacts.apis.io/farmbrite/authentication/farmbrite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/farmbrite-authentication.yml
- group: auth
  href: https://artifacts.apis.io/farmbrite/security/farmbrite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farmbrite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.farmbrite.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.farmbrite.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.farmbrite.com/
- group: operate
  title: ''
  type: Support
  url: https://help.farmbrite.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.farmbrite.com/terms
created: '2026-11-09'
description: Farmbrite provides all‑in‑one farm management software designed for modern farmers to run thriving crop and livestock operations. The platform integrates field planning, livestock tracking, inventory, sales, and reporting into a single cloud‑based solution, helping users increase productivity, reduce busywork, and grow their businesses. Start a free trial to experience the comprehensive tools for farm management.
image: https://static.wixstatic.com/media/d128e0_d58f19a3dd8447b59b6d8ed0edad4874~mv2.png/v1/fill/w_472,h_357,al_c/d128e0_d58f19a3dd8447b59b6d8ed0edad4874~mv2.png
layout: provider
modified: '2026-11-09'
name: Farmbrite
nav: Providers
network: true
overview: 'Farmbrite publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Animals & Livestock API, Animals & Livestock > Feedings API, Animals & Livestock > Grazings / Movements API, and 27 more. Tagged areas include Agriculture, Farm Management, Software, Software-as-a-Service, and Farmbrite.


  The Farmbrite catalog on APIs.io includes 1 Spectral governance ruleset.


  Farmbrite''s developer surface includes pricing, engineering blog, getting-started guide, authentication, documentation, support, and 18 more developer resources.'
plans:
- name: Farmbrite Plans Pricing
  plan_count: 11
  slug: farmbrite-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Farmbrite API Rules
  rule_count: 47
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 4
  slug: farmbrite-rules
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.1
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 54.3
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Farmbrite Authentication
  slug: farmbrite-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Farmbrite Domain Security
  slug: farmbrite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: farmbrite
tags:
- Agriculture
- Farm Management
- Software
- Software-as-a-Service
- Farmbrite
website: https://www.farmbrite.com/
---
