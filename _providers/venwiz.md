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
- group: auth
  href: https://artifacts.apis.io/venwiz/security/venwiz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/venwiz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.venwiz.com/
- group: operate
  title: Help and support
  type: Support
  url: https://www.venwiz.com/help-support/
- group: company
  title: ''
  type: Blog
  url: https://www.venwiz.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.venwiz.com/privacy-policy/
- group: start
  title: Book a Demo
  type: SignUp
  url: https://www.venwiz.com/book-a-demo
created: '2026-07-17'
description: Venwiz is a Bengaluru, India based B2B digital platform for the procurement of industrial and infrastructural project services, covering both CapEx and MRO requirements for the manufacturing sector. Founded in 2020 by Rajesh Reddy and Sandesh Paturi, it operates a marketplace that connects industrial buyers with a verified, pan-India database of service vendors, adding vendor discovery, order expediting, project management tooling and vendor intelligence on top. Backed by Accel and other investors (~$11.4M raised), Venwiz digitises what has traditionally been an offline, relationship-driven industrial services procurement process. No public developer API, OpenAPI/Swagger definition, SDK, or documentation surface is published as of this enrichment pass; the public presence is a marketing/content website plus a login-gated application.
image: https://www.venwiz.com/wp-content/uploads/2023/09/Ven-Logo-Light-Colour-5.png
layout: provider
modified: '2026-07-21'
name: Venwiz
nav: Providers
network: true
overview: 'Venwiz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Services, Procurement, Manufacturing, and Industrial.


  Venwiz''s developer surface includes support, engineering blog, signup flow, and 3 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 10.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.55
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/venwiz/venwiz-2026-09-02T165653.png
security:
- kind: domain-security
  name: Venwiz Domain Security
  slug: venwiz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: venwiz
tags:
- Company
- Services
- Procurement
- Manufacturing
- Industrial
- Marketplace
- Vendor Management
- Cap EX
- MRO
- India
website: https://www.venwiz.com/
---
