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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/pexapark/llms/pexapark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pexapark-llms.txt
- group: agent
  href: https://artifacts.apis.io/pexapark/well-known/pexapark-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pexapark-well-known.yml
- group: other
  href: https://artifacts.apis.io/pexapark/hosts/pexapark-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pexapark-hosts.yml
- group: other
  href: https://artifacts.apis.io/pexapark/vendors/pexapark-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pexapark-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://pexapark.com/register-with-pexapark/
- group: commercial
  title: ''
  type: Pricing
  url: https://pexapark.com/blog/pricing-an-upside-share-into-a-ppa/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pexapark.com/developers/
- group: auth
  href: https://artifacts.apis.io/pexapark/security/pexapark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pexapark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pexapark.com
- group: company
  title: ''
  type: Blog
  url: https://pexapark.com/blog/about-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pexapark.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pexapark.com/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://pexapark.com/contacts/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://app.pexapark.com/api/mcp
  - status: 401
    url: https://go.pexapark.com/api/mcp
  - status: 200
    url: https://pexapark.com
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Pexapark provides a cloud‑based platform that simplifies the financing, trading and risk management of renewable energy assets. Their solutions help asset owners, investors and off‑takers to model, price and hedge power purchase agreements, access market data and optimize portfolio performance across solar, wind and storage projects. The company offers market outlooks, pricing assessments, advisory services and a data‑driven marketplace to accelerate clean‑energy transactions worldwide.
layout: provider
modified: '2026-12-18'
name: Pexapark
nav: Providers
network: true
overview: 'Pexapark is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Renewable Energy, Cleantech, Software-as-a-Service, and Marketplace.


  Pexapark''s developer surface includes signup flow, pricing, engineering blog, and 10 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 15.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.2
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pexapark Domain Security
  slug: pexapark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pexapark
tags:
- Energy
- Renewable Energy
- Cleantech
- Software-as-a-Service
- Marketplace
website: https://pexapark.com
---
