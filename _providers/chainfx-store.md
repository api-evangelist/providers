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
api_count: 1
apis:
- description: ChainFX provides a digital FX payments platform with tools and calculators; API details are documented on the website.
  name: ChainFX API
  slug: chainfx-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/chainfx-store/llms/chainfx-store-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chainfx-store-llms.txt
- group: other
  href: https://artifacts.apis.io/chainfx-store/hosts/chainfx-store-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chainfx-store-hosts.yml
- group: auth
  href: https://artifacts.apis.io/chainfx-store/security/chainfx-store-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chainfx-store-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chainfx.in/
- group: docs
  title: ''
  type: Documentation
  url: https://chainfx.in/about
- group: company
  title: ''
  type: Blog
  url: https://chainfx.in/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chainfx.in/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chainfx.in/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://chainfx.in/contact
- group: commercial
  href: https://artifacts.apis.io/chainfx-store/terms/chainfx-store-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chainfx-store-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chainfx-store/privacy/chainfx-store-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chainfx-store-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/chainfx-store/ai-preferences/chainfx-store-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chainfx-store-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chainfx-store/data-license/chainfx-store-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chainfx-store-data-license.yml
coverage:
  checked: '2026-11-03'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found on the provider's hosts.
  evidence:
  - status: 200
    url: https://chainfx.in/about
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: ChainFX Payments provides a digital FX payments platform enabling instant buying and selling of digital assets such as USDT and EURUSD with real-time PIX settlement. It offers a suite of free crypto and forex trading tools, fee calculators, and exchange comparisons, serving users in India, UAE, and globally. The service is web-based, free to use, and emphasizes transparency and security.
layout: provider
modified: '2026-11-03'
name: ChainFX Payments
nav: Providers
network: true
overview: 'ChainFX Payments is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Cryptocurrency, Foreign Exchange, and Tools.


  ChainFX Payments'' developer surface includes documentation, engineering blog, support, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 16.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.43
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chainfx-store/chainfx-store-2026-12-08T195759.png
security:
- kind: domain-security
  name: ChainFX Payments Domain Security
  slug: chainfx-store-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chainfx-store
tags:
- Fintech
- Payments
- Cryptocurrency
- Foreign Exchange
- Tools
website: https://chainfx.in/
---
