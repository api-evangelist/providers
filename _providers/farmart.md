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
- group: company
  title: ''
  type: Website
  url: https://farmart.co
- group: company
  title: ''
  type: About
  url: https://farmart.co/about-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://farmart.co/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://farmart.co/contact-us
- group: auth
  href: https://artifacts.apis.io/farmart/security/farmart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farmart-domain-security.yml
created: '2026-07-17'
description: FarMart is an AI-powered food sourcing and procurement platform that connects suppliers, food manufacturers, processors, and logistics providers across the global food and energy supply chain. It provides end-to-end procurement infrastructure including verified supplier discovery, five-minute AI-powered KYC verification, compliance management, market-to-factory batch traceability, automated invoicing and e-way bill generation, and real-time payment settlement in one to four hours. FarMart serves food companies, HoReCa (hospitality) buyers, and bio-fuel supply chains, with a network spanning 100+ premium buyers, 50+ food categories, and 10,000+ suppliers.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/farmart.png
layout: provider
modified: '2026-07-19'
name: FarMart
nav: Providers
network: true
overview: 'FarMart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Food Supply Chain, and Procurement.


  FarMart''s developer surface includes support and 4 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 19.5
      score: 4.4
      weight: 0.15
    base: 7.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.2
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/farmart/farmart-2026-07-25T214231.png
security:
- kind: domain-security
  name: FarMart Domain Security
  slug: farmart-domain-security
  summary_line: TLSv1.3 · DMARC
slug: farmart
tags:
- Company
- Agriculture
- AgTech
- Food Supply Chain
- Procurement
- Payments
- Traceability
- Logistics
website: https://farmart.co
---
