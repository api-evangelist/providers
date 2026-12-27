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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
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
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/morado/security/morado-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/morado-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.moradocolombia.com/
- group: company
  title: ''
  type: About
  url: https://www.moradocolombia.com/sobre-morado
- group: start
  title: ''
  type: SignUp
  url: https://www.moradocolombia.com/solicita-tu-credito
- group: commercial
  title: ''
  type: Pricing
  url: https://www.moradocolombia.com/tasas-y-tarifas
- group: operate
  title: ''
  type: Support
  url: https://www.moradocolombia.com/centro-de-informacion
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moradocolombia.com/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moradocolombia.com/politicas-de-privacidad
- group: agent
  href: https://artifacts.apis.io/morado/mcp/morado-mcp.yml
  title: Morado Wix Site MCP
  type: MCPServer
  url: mcp/morado-mcp.yml
- group: agent
  href: https://artifacts.apis.io/morado/llms/morado-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/morado-llms.txt
- group: commercial
  href: https://artifacts.apis.io/morado/terms/morado-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/morado-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/morado/privacy/morado-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/morado-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/morado/eligibility/morado-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/morado-eligibility.yml
created: '2026-07-17'
description: Morado is a Colombian fintech and B2B marketplace for the beauty and wellness industry across Latin America, founded in 2022 by Angela Maria Acosta (an early Rappi employee). It is the "everything store for beauty shops" — giving salons, spas, and independent beauty entrepreneurs (a workforce that is majority women) access to intelligent credit, working-capital lines, inventory supply, inventory management, last-mile logistics, and digital tools through a 100% digital process, even for businesses without a traditional financial history. Credit applications run over WhatsApp with 30/60/90-day revolving lines and 3-12 month term products, serving 32,000+ micro-business clients. Backed by QED Investors, Andreessen Horowitz, Tiger Global, H20 Capital, Latitud, and Village Global. Public surface is the moradocolombia.com marketing/credit site (built on Wix) — no first-party developer API, though the Wix site exposes a hosted MCP endpoint and an llms.txt.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/morado.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.moradocolombia.com over HTTP; 10 tools listed.
  name: Morado Wix Site MCP
  slug: morado-wix-site-mcp
modified: '2026-07-20'
name: Morado
nav: Providers
network: true
overview: 'Morado is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Fintech, Beauty, and Wellness.


  Morado''s developer surface includes signup flow, pricing, support, and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 16.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.14
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 15.1
  provenance:
    mcp: platform-generated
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
screenshot: https://apis.io/screenshots/morado/morado-2026-08-07T184258.png
security:
- kind: domain-security
  name: Morado Domain Security
  slug: morado-domain-security
  summary_line: TLSv1.3 · HSTS
slug: morado
tags:
- Company
- Marketplace
- Fintech
- Beauty
- Wellness
- Lending
- Credit
- Colombia
- Latin America
- B2B
website: https://www.moradocolombia.com/
---
