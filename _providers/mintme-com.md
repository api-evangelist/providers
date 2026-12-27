---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: Public REST API v2 for MintMe providing market data and token information.
  name: MintMe API
  slug: mintme-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mintme-com/plans/mintme-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mintme-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mintme-com/conformance/mintme-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mintme-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mintme-com/llms/mintme-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mintme-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mintme-com/hosts/mintme-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mintme-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mintme-com/vendors/mintme-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mintme-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.mintme.com/news
- group: auth
  href: https://artifacts.apis.io/mintme-com/security/mintme-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mintme-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mintme.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.mintme.com/dev/documentation/v2
- group: docs
  title: ''
  type: APIReference
  url: https://www.mintme.com/dev/documentation/v2
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mintme.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mintme.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.mintme.com/kb
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://www.mintme.com/mcp
  - status: null
    url: https://mintme.com/mcp
  - status: 200
    url: https://www.mintme.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-09'
description: MintMe is a cryptocurrency exchange and token creation platform founded in 2018 by ABC Hosting Ltd. It enables users to create, trade, and manage their own coins, tokens, or meme tokens without KYC requirements. The service offers a public market for token trading, a press kit, documentation, and API access for developers to integrate minting and trading functionalities into their applications. MintMe supports a wide range of crypto assets and provides tools for token listing, market data, and community engagement.
image: https://www.mintme.com/build/images/ogImage.ec68da26..png
layout: provider
modified: '2026-12-09'
name: MintMe
nav: Providers
network: true
overview: 'MintMe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Exchange, and Token Creation.


  MintMe''s developer surface includes documentation, API reference, support, and 10 more developer resources.'
plans:
- name: MintMe Plans Pricing
  plan_count: 28
  slug: mintme-com-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.04
      facet: regulatory
      mean: 20.6
      score: 20.9
      weight: 0.15
    base: 21.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.54
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 21.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MintMe Domain Security
  slug: mintme-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mintme-com
tags:
- Company
- Cryptocurrency
- Exchange
- Token Creation
website: https://www.mintme.com
---
