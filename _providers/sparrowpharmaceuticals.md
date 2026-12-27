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
  href: https://artifacts.apis.io/sparrowpharmaceuticals/hosts/sparrowpharmaceuticals-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sparrowpharmaceuticals-hosts.yml
- group: other
  href: https://artifacts.apis.io/sparrowpharmaceuticals/vendors/sparrowpharmaceuticals-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sparrowpharmaceuticals-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sparrowpharmaceuticals/security/sparrowpharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sparrowpharmaceuticals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sparrowpharma.com
- group: operate
  title: ''
  type: Support
  url: https://sparrowpharma.com/contact
- group: company
  title: ''
  type: Newsroom
  url: https://sparrowpharma.com/news
- group: other
  title: ''
  type: Leadership
  url: https://sparrowpharma.com/leadership
- group: company
  title: ''
  type: About
  url: https://sparrowpharma.com/company-overview
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sparrowpharma/about/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/sparrowpharma
coverage:
  checked: '2026-12-24'
  detail: sparrowpharma.com is the Squarespace corporate site of a clinical-stage biopharma (clofutriben, HSD-1 inhibitor) that links no developer portal, docs or API, and the OpenAPI/Swagger/GraphQL paths probed on it and api.sparrowpharma.com returned nothing.
  evidence:
  - status: 200
    url: https://sparrowpharma.com
  - status: 404
    url: https://sparrowpharma.com/openapi.json
  - status: 404
    url: https://sparrowpharma.com/swagger.json
  - status: 404
    url: https://sparrowpharma.com/graphql
  reason: not-a-software-company
  state: none
created: '2026-12-22'
description: Sparrow Pharmaceuticals is a clinical-stage biopharmaceutical company developing novel, targeted therapies for disorders of corticosteroid excess and cardiometabolic disease. Leveraging insights into the intracellular regulation of cortisol, its lead candidate clofutriben is an HSD-1 inhibitor designed to reduce elevated intracellular cortisol, starting with type 2 diabetes (the CAPTAIN-T2D clinical trial). The company publishes no public developer API; this profile records its corporate web presence.
image: http://static1.squarespace.com/static/60256989c443974030a9ee9e/t/60784abedf159c19044ffe2c/1618496192206/Sparrow_Logo_RGB_CORE_Horizontal.png?format=1500w
layout: provider
modified: '2026-12-24'
name: Sparrow Pharmaceuticals
nav: Providers
network: true
overview: 'Sparrow Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharmaceutical, Pharmaceuticals, Clinical Stage, and Cardiometabolic.


  Sparrow Pharmaceuticals'' developer surface includes support and 9 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 6.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.58
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sparrow Pharmaceuticals Domain Security
  slug: sparrowpharmaceuticals-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sparrowpharmaceuticals
tags:
- Company
- Biopharmaceutical
- Pharmaceuticals
- Clinical Stage
- Cardiometabolic
- Diabetes
- Healthcare
website: https://sparrowpharma.com
---
