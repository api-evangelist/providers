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
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 12.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://guruhotel.com
- group: commercial
  title: ''
  type: Pricing
  url: https://guruhotel.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://guruhotel.com/blog
- group: operate
  title: ''
  type: Support
  url: https://guruhotel.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://manager.guruhotel.com
- group: build
  title: ''
  type: Integrations
  url: https://guruhotel.com/integrations
- group: agent
  href: https://artifacts.apis.io/guruhotel/llms/guruhotel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/guruhotel-llms.txt
- group: auth
  href: https://artifacts.apis.io/guruhotel/security/guruhotel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guruhotel-domain-security.yml
created: '2026-07-17'
description: 'GuruHotel is AI-native direct-booking infrastructure for independent hotels: an AI-powered hotel website builder, a conversion-optimized direct booking engine, and a Stripe-powered payment-orchestration platform that turns a hotel''s official website into a commission-free direct booking channel with real-time inventory, multi-currency checkout and a guest-first experience. Founded in 2019, GuruHotel is trusted by 1000+ hotels, serves 200,000+ guests a year and processes $15M+ in annual gross booking value across the United States, Mexico, the Caribbean and Europe. It connects to hotel PMS platforms directly (Cloudbeds) and through Channex (280+ PMS incl. Mews, apaleo, Oracle OPERA Cloud, Guesty, Hostaway), plus Google for Hotels. GuruHotel is a portfolio company of 500 Global and Anthemis.'
image: https://guruhotel.com/images/brand/guruhotel-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at guruhotel.com over HTTP; 6 tools listed.
  name: GuruHotel MCP Server
  slug: guruhotel
modified: '2026-07-19'
name: GuruHotel
nav: Providers
network: true
overview: 'GuruHotel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hotels, Hospitality, Travel, and Booking.


  GuruHotel''s developer surface includes pricing, engineering blog, support, and 5 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 19.5
      score: 1.0
      weight: 0.15
    base: 11.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.28
  coverage:
    artifact_dirs: 7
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
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 8.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/guruhotel/guruhotel-2026-07-25T220440.png
security:
- kind: domain-security
  name: GuruHotel Domain Security
  slug: guruhotel-domain-security
  summary_line: TLSv1.3 · DMARC
slug: guruhotel
tags:
- Company
- Hotels
- Hospitality
- Travel
- Booking
- Direct Booking
- Payments
- PMS
- Website Builder
website: https://guruhotel.com
---
