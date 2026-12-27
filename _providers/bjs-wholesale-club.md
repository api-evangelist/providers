---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: BJ's Wholesale Club Agentic Access
  operation_count: 7
  slug: bjs-wholesale-club-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.bjs.com/v1
  baseurl_source: spec
  description: The Clubs API from BJ's Wholesale Club — 1 operation(s) for clubs.
  name: BJ's Wholesale Club Clubs API
  slug: bjs-wholesale-club-clubs-api
- baseURL: https://api.bjs.com/v1
  baseurl_source: spec
  description: The Inventory API from BJ's Wholesale Club — 1 operation(s) for inventory.
  name: BJ's Wholesale Club Inventory API
  slug: bjs-wholesale-club-inventory-api
- baseURL: https://api.bjs.com/v1
  baseurl_source: spec
  description: The Membership API from BJ's Wholesale Club — 1 operation(s) for membership.
  name: BJ's Wholesale Club Membership API
  slug: bjs-wholesale-club-membership-api
- baseURL: https://api.bjs.com/v1
  baseurl_source: spec
  description: The Orders API from BJ's Wholesale Club — 2 operation(s) for orders.
  name: BJ's Wholesale Club Orders API
  slug: bjs-wholesale-club-orders-api
- baseURL: https://api.bjs.com/v1
  baseurl_source: spec
  description: The Products API from BJ's Wholesale Club — 2 operation(s) for products.
  name: BJ's Wholesale Club Products API
  slug: bjs-wholesale-club-products-api
artifact_total: 46
collections:
- collection_type: open
  name: BJ's Wholesale Club Partner Clubs API
  slug: open-bjs-wholesale-club-clubs-api
- collection_type: open
  name: BJ's Wholesale Club Partner Clubs Inventory API
  slug: open-bjs-wholesale-club-inventory-api
- collection_type: open
  name: BJ's Wholesale Club Partner Clubs Membership API
  slug: open-bjs-wholesale-club-membership-api
- collection_type: open
  name: BJ's Wholesale Club Partner Clubs Orders API
  slug: open-bjs-wholesale-club-orders-api
- collection_type: open
  name: BJ's Wholesale Club Partner Clubs Products API
  slug: open-bjs-wholesale-club-products-api
common:
- group: agent
  href: https://artifacts.apis.io/bjs-wholesale-club/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bjs-wholesale-club/rules/bjs-wholesale-club-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bjs-wholesale-club-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bjs-wholesale-club/rules/bjs-wholesale-club-rules.yml
  title: ''
  type: Spectral
  url: rules/bjs-wholesale-club-rules.yml
- group: design
  href: https://artifacts.apis.io/bjs-wholesale-club/rules/bjs-wholesale-club-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bjs-wholesale-club-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bjs-wholesale-club/rules/bjs-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bjs-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bjs-wholesale-club/json-ld/bjs-wholesale-club-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bjs-wholesale-club-context.jsonld
- group: design
  href: https://artifacts.apis.io/bjs-wholesale-club/vocabulary/bjs-wholesale-club-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bjs-wholesale-club-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bjs-wholesale-club/data-model/bjs-wholesale-club-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bjs-wholesale-club-data-model.yml
- group: design
  href: https://artifacts.apis.io/bjs-wholesale-club/errors/bjs-wholesale-club-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bjs-wholesale-club-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bjs-wholesale-club/conformance/bjs-wholesale-club-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bjs-wholesale-club-conformance.yml
- group: other
  href: https://artifacts.apis.io/bjs-wholesale-club/hosts/bjs-wholesale-club-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bjs-wholesale-club-hosts.yml
- group: other
  href: https://artifacts.apis.io/bjs-wholesale-club/vendors/bjs-wholesale-club-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bjs-wholesale-club-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BJs
- group: commercial
  href: https://artifacts.apis.io/bjs-wholesale-club/plans/bjs-wholesale-club-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bjs-wholesale-club-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bjs-wholesale-club/rate-limits/bjs-wholesale-club-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bjs-wholesale-club-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bjs-wholesale-club/finops/bjs-wholesale-club-finops.yml
  title: ''
  type: FinOps
  url: finops/bjs-wholesale-club-finops.yml
- group: other
  href: https://artifacts.apis.io/bjs-wholesale-club/capabilities/bjs-wholesale-club-capability-edges.yml
  title: BJ's Wholesale Club Business Capability Map
  type: CapabilityMap
  url: capabilities/bjs-wholesale-club-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bjs-wholesale-club/agentic-access/bjs-wholesale-club-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bjs-wholesale-club-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bjs-wholesale-club/security/bjs-wholesale-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bjs-wholesale-club-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bjs-wholesale-club/authentication/bjs-wholesale-club-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bjs-wholesale-club-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.bjs.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bjs.com/content/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bjs.com/content/terms-and-conditions
- group: start
  title: ''
  type: Signup
  url: https://www.bjs.com/content/membership
- group: operate
  title: ''
  type: Support
  url: https://www.bjs.com/content/help-center
- group: design
  href: https://artifacts.apis.io/bjs-wholesale-club/rules/bjs-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/bjs-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bjs-wholesale-club/vocabulary/bjs-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/bjs-vocabulary.yaml
coverage:
  checked: '2026-12-07'
  detail: All attempted OpenAPI spec URLs on api.bjs.com returned 404 and no API documentation host was found.
  evidence:
  - status: 404
    url: https://api.bjs.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-03-21'
description: BJ's Wholesale Club is a leading operator of membership warehouse clubs concentrated primarily on the eastern half of the United States. BJ's offers its members significant savings on a wide assortment of merchandise, including fresh foods, groceries, household essentials, and general merchandise. The company operates over 230 clubs and is focused on digital transformation, offering APIs to partners for product data, inventory, pricing, and order management integrations.
examples:
- key_count: 5
  name: Bjs Membership Example
  slug: bjs-membership-example
- key_count: 9
  name: Bjs Order Example
  slug: bjs-order-example
- key_count: 12
  name: Bjs Product Example
  slug: bjs-product-example
features:
- description: Supports membership-based access model for in-club and online purchasing, including membership verification and renewal.
  name: Membership Management
- description: Broad product assortment including fresh foods, groceries, household essentials, electronics, and general merchandise available via digital commerce integrations.
  name: Product Catalog
- description: Online ordering and delivery capabilities integrating with BJ's digital platform for partner fulfillment and affiliate programs.
  name: Digital Commerce
- description: Buy Online, Pick Up In Club capabilities available through BJ's digital platform for member convenience.
  name: Curbside Pickup
- description: Real-time inventory status across BJ's club locations, supporting in-club and curbside pickup fulfillment routing.
  name: Inventory Availability
- description: Find BJ's club locations by ZIP code with hours, services, and amenities including gas stations, optical, and tire centers.
  name: Club Locator
finops:
- has_sources: false
  method: generated
  name: BJ's Wholesale Club Finops
  primary_unit: request
  service_category: API
  slug: bjs-wholesale-club-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bjs-wholesale-club.png
integrations:
- description: BJ's affiliate program is managed through CJ Affiliate (Commission Junction) for tracking and payments.
  name: Commission Junction
- description: Product feeds integrated with Google Shopping for product discovery and advertising.
  name: Google Shopping
- description: BJ's grocery delivery is available through the Instacart platform for same-day delivery to members.
  name: Instacart
json_schemas:
- name: BJS Membership
  property_count: 5
  slug: bjs-membership
- name: BJS Order
  property_count: 9
  slug: bjs-order
- name: BJS Product
  property_count: 12
  slug: bjs-product
json_structures:
- name: Bjs Membership Structure
  property_count: 0
  slug: bjs-membership-structure
- name: Bjs Order Structure
  property_count: 0
  slug: bjs-order-structure
- name: Bjs Product Structure
  property_count: 0
  slug: bjs-product-structure
jsonld:
- class_count: 5
  name: Bjs Context
  property_count: 0
  slug: bjs-context
- class_count: 10
  name: Bjs Wholesale Club Context
  property_count: 43
  slug: bjs-wholesale-club-context
layout: provider
modified: '2026-05-19'
name: BJ's Wholesale Club
nav: Providers
network: true
overview: 'BJ''s Wholesale Club publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Clubs API, Inventory API, Membership API, and 2 more. Tagged areas include E-Commerce, Membership, Retail, and Wholesale.


  The BJ''s Wholesale Club catalog on APIs.io includes 2 JSON-LD contexts and 4 Spectral governance rulesets.


  BJ''s Wholesale Club''s developer surface includes authentication, signup flow, support, and 24 more developer resources.'
plans:
- name: BJ's Wholesale Club Plans Pricing
  plan_count: 3
  slug: bjs-wholesale-club-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: BJ's Wholesale Club Rate Limits
  slug: bjs-wholesale-club-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 5
  extends: []
  name: BJ's Wholesale Club — bjs rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 5
  slug: bjs-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: BJ's Wholesale Club — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: bjs-wholesale-club-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: BJ's Wholesale Club API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: bjs-wholesale-club-rules
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: BJ's Wholesale Club API Rules
  rule_count: 10
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 8
  slug: bjs-wholesale-club-spectral-rules
score:
  band: developing
  composite: 40.4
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
    base: 40.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.44
  coverage:
    artifact_dirs: 32
    catalog_earned: 62.0
    catalog_earned_first_party: 0.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 72.0
    developer_ergonomics: 27.3
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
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
screenshot: https://apis.io/screenshots/bjs-wholesale-club/bjs-wholesale-club-2026-10-11T183857.png
security:
- kind: authentication
  name: BJ's Wholesale Club Authentication
  slug: bjs-wholesale-club-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: BJ's Wholesale Club Domain Security
  slug: bjs-wholesale-club-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: bjs-wholesale-club-create-and-get-order
  slug: bjs-wholesale-club-create-and-get-order
  url: https://artifacts.apis.io/bjs-wholesale-club/skills/bjs-wholesale-club-create-and-get-order.md
slug: bjs-wholesale-club
tags:
- E-Commerce
- Membership
- Retail
- Wholesale
use_cases:
- description: Partner programs enabling affiliate marketers to promote BJ's membership and products with commission-based compensation.
  name: Affiliate Marketing
- description: Access product catalog and pricing data to enable comparison shopping and product listing integrations.
  name: Product Data Integration
- description: Verify BJ's membership status for partner benefits and co-branded programs.
  name: Membership Verification
- description: Manage orders through BJ's digital commerce platform for dropship and fulfillment partnerships.
  name: Order Management
- description: Route orders to the nearest club with available inventory for curbside pickup or local delivery fulfillment.
  name: Inventory Routing
website: https://www.bjs.com
---
