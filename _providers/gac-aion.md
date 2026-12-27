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
  href: https://artifacts.apis.io/gac-aion/hosts/gac-aion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gac-aion-hosts.yml
- group: other
  href: https://artifacts.apis.io/gac-aion/vendors/gac-aion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gac-aion-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gac-aion.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gac-aion.com/en/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.gac-aion.com/en/blog
- group: auth
  href: https://artifacts.apis.io/gac-aion/security/gac-aion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gac-aion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gac-aion.com
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing known API hosts.
  evidence:
  - status: 0
    url: https://api.gac-aion.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: GAC AION is a Chinese automotive exporter specializing in the AION line of electric vehicles. The company offers a range of models such as AION V, Y Plus, i60, UT, and ES, providing customization, pricing, and shipping options to markets across Africa, the Middle East, and Central Asia. It operates an export desk via WhatsApp for inquiries and publishes detailed product information, pricing guides, and market details on its website.
layout: provider
modified: '2026-12-02'
name: Gac Aion
nav: Providers
network: true
overview: 'Gac Aion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Export, Electric Vehicles, China, and B2B.


  Gac Aion''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.33
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gac-aion/gac-aion-2026-12-08T211231.png
security:
- kind: domain-security
  name: Gac Aion Domain Security
  slug: gac-aion-domain-security
  summary_line: TLSv1.3 · HSTS
slug: gac-aion
tags:
- Automotive
- Export
- Electric Vehicles
- China
- B2B
website: https://www.gac-aion.com
---
