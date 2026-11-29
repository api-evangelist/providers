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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Provides REST endpoints for historical end‑of‑day prices, corporate actions, fundamentals and symbol lists. Access requires an API key passed as a query parameter.
  name: EODData API
  slug: eoddata-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/eoddata-com/hosts/eoddata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eoddata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/eoddata-com/vendors/eoddata-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eoddata-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://eoddata.com/Register.aspx
- group: auth
  href: https://artifacts.apis.io/eoddata-com/security/eoddata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eoddata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eoddata.com
- group: docs
  title: ''
  type: Documentation
  url: https://eoddata.com/products/api.aspx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eoddata.com/about/terms.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eoddata.com/about/privacy.aspx
- group: operate
  title: ''
  type: Support
  url: https://eoddata.com/support/faq.aspx
- group: start
  title: ''
  type: GettingStarted
  url: https://eoddata.com/products/api.aspx
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://eoddata.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: EODData provides end‑of‑day and historical stock market data covering a wide range of exchanges worldwide. Their API offers historical prices, corporate actions, fundamentals, and symbol lists in multiple formats, supporting developers, traders, and financial analysts seeking reliable market data for back‑testing, research, and integration into applications. The service includes tools, membership levels, and extensive documentation to help users retrieve and use the data efficiently.
layout: provider
modified: '2026-11-14'
name: EODData
nav: Providers
network: true
overview: 'EODData is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Stock Data, Historical Data, Intraday Data, and Data Feed.


  EODData''s developer surface includes signup flow, documentation, support, getting-started guide, and 6 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 16.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.7
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 26.2
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 13.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EODData Domain Security
  slug: eoddata-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eoddata-com
tags:
- Stock Data
- Historical Data
- Intraday Data
- Data Feed
website: https://eoddata.com
---
