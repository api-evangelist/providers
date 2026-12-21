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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/anewfn-api/llms/anewfn-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anewfn-api-llms.txt
- group: agent
  href: https://artifacts.apis.io/anewfn-api/well-known/anewfn-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anewfn-api-well-known.yml
- group: other
  href: https://artifacts.apis.io/anewfn-api/hosts/anewfn-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anewfn-api-hosts.yml
- group: other
  href: https://artifacts.apis.io/anewfn-api/vendors/anewfn-api-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anewfn-api-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anewfn.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://anewfn.com/help
- group: start
  title: ''
  type: SignUp
  url: https://anewfn.com/register?reg_source=front_image
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anewfn.com/privacy
- group: auth
  href: https://artifacts.apis.io/anewfn-api/security/anewfn-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anewfn-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anewfn.com/
- group: docs
  title: ''
  type: Documentation
  url: https://anewfn.com/api/docs
coverage:
  checked: '2026-12-15'
  detail: The provider's documentation is available as markdown but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found despite probing common spec URLs.
  evidence:
  - status: 200
    url: https://anewfn.com/api/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: aNewFN provides free real-time share prices, Level 2 order books, charts, news, watchlists, and portfolio tracking for private investors. It offers market data for London Stock Exchange, US exchanges, forex, gold, precious metals, and Bitcoin, without brokerage services or financial advice. The site includes API documentation, a knowledge base, and video tutorials to help users get started with its free data services.
image: https://anewfn.com/images/clem-knowledge-base.jpg
layout: provider
modified: '2026-12-14'
name: aNewFN
nav: Providers
network: true
overview: 'aNewFN is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Market Data, Real-Time, and Free.


  aNewFN''s developer surface includes support, signup flow, documentation, and 8 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 20.6
      score: 16.2
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.22
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 16.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: aNewFN Domain Security
  slug: anewfn-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: anewfn-api
tags:
- Company
- Finance
- Market Data
- Real-Time
- Free
website: https://anewfn.com/
---
