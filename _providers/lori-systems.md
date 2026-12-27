---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/lori-systems/hosts/lori-systems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lori-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/lori-systems/vendors/lori-systems-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lori-systems-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lori-systems/security/lori-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lori-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lorisystems.com
- group: other
  title: ''
  type: RateCard
  url: https://ratecard.lorisystems.com
- group: company
  title: ''
  type: Careers
  url: https://lorisystems.bamboohr.com/jobs/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Lori-Systems
- group: company
  title: ''
  type: LinkedIn
  url: https://ke.linkedin.com/company/lori-systems
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/lori-systems
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://lorisystems.bamboohr.com/api/mcp
  - status: 403
    url: https://lorisystems.com/mcp
  - status: 200
    url: https://lorisystems.com
  reason: partner-login
  state: gated
created: '2026-05-24'
description: Lori Systems is a Nairobi-headquartered, pan-African digital freight platform that matches cargo owners with vetted transporters to coordinate long-haul trucking across the continent. Founded in 2016 by Josh Sandler, Jean-Claude Homawoo, and Ernest Gichini Ngaruiya, the company is now led by CEO Uche Ogboi and runs operations from offices in Kenya, Nigeria, and Uganda, moving cargo across roughly 12 African countries with a network of 20,000+ trucks and over $10B of cargo facilitated. The platform offers shippers instant rate estimates, load matching, real-time shipment tracking, electronic proof of delivery, and integrated payments, while giving transporters access to cargo orders, truck-availability management, and prompt payment on delivery. Lori operates a public rate-card tool at ratecard.lorisystems.com, but does not publish a public developer API, SDK, or open OpenAPI specification; its GitHub organization is limited to small internal-tooling repositories (a Singer.io
  tap for Freshsales, a BambooHR Python client, a Kubernetes Terraform provider, and similar utilities) rather than a customer-facing API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lori-systems.png
layout: provider
modified: '2026-05-24'
name: Lori Systems
nav: Providers
network: true
overview: 'Lori Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Freight, Trucking, Cargo, and Supply Chain.


  Lori Systems'' developer surface includes GitHub presence and 8 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.51
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - kenya
    - nigeria
    - uganda
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 3.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lori-systems/lori-systems-2026-06-20T184724.png
security:
- kind: domain-security
  name: Lori Systems Domain Security
  slug: lori-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lori-systems
tags:
- Logistics
- Freight
- Trucking
- Cargo
- Supply Chain
- Transportation
- Marketplace
- Africa
- East Africa
- West Africa
- Kenya
- Nigeria
- Uganda
- Digital Freight
- Last Mile Delivery
website: https://lorisystems.com
---
