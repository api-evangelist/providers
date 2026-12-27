---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API documentation for Swan Bitcoin services, though no machine‑readable spec is available.
  name: Swan Bitcoin API
  slug: swan-bitcoin-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/swanbitcoin/plans/swanbitcoin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swanbitcoin-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/swanbitcoin/llms/swanbitcoin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swanbitcoin-llms.txt
- group: agent
  href: https://artifacts.apis.io/swanbitcoin/well-known/swanbitcoin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swanbitcoin-well-known.yml
- group: other
  href: https://artifacts.apis.io/swanbitcoin/hosts/swanbitcoin-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/swanbitcoin-hosts.yml
- group: other
  href: https://artifacts.apis.io/swanbitcoin/vendors/swanbitcoin-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/swanbitcoin-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.swanbitcoin.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.swanbitcoin.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.swanbitcoin.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://swanbitcoin.statuspage.io/
- group: start
  title: ''
  type: SignUp
  url: https://www.swanbitcoin.com/signup/
- group: auth
  title: ''
  type: Security
  url: https://www.swanbitcoin.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.swanbitcoin.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.swanbitcoin.com/media/
- group: other
  title: ''
  type: Leadership
  url: https://www.swanbitcoin.com/private/team/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.swanbitcoin.com/hc/en-us/categories/19376371349911-Getting-Started-Account-Basics
- group: docs
  title: ''
  type: Documentation
  url: https://help.swanbitcoin.com/
- group: auth
  href: https://artifacts.apis.io/swanbitcoin/security/swanbitcoin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swanbitcoin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.swanbitcoin.com
coverage:
  checked: '2026-12-22'
  detail: API documentation is public but no OpenAPI/AsyncAPI/GraphQL spec was found at the API host.
  evidence:
  - status: 404
    url: https://api.swanbitcoin.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Swan Bitcoin provides regulated Bitcoin custody and investment solutions for families, trusts, businesses and high‑net‑worth individuals. It offers Bitcoin IRA, private vaults, and a proprietary Bitcoin exchange (RBX) while emphasizing security, compliance (SOC 2 Type 2) and personalized service. The platform includes educational resources, a blog, and a support center to help clients manage real Bitcoin holdings.
image: https://www.datocms-assets.com/65699/1744802064-swan-wealth-platform-opengraph.png?fit=crop&w=1200&h=630&fm=jpg&q=65&auto=compress%2Cformat
layout: provider
modified: '2026-12-22'
name: Swan Bitcoin
nav: Providers
network: true
overview: 'Swan Bitcoin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bitcoin, Custody, Investment, and Financial Services.


  Swan Bitcoin''s developer surface includes support, signup flow, getting-started guide, documentation, and 14 more developer resources.'
plans:
- name: Swan Bitcoin Plans Pricing
  plan_count: 2
  slug: swanbitcoin-plans-pricing
random_paper: 25
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 25.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Swan Bitcoin Domain Security
  slug: swanbitcoin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: swanbitcoin
tags:
- Company
- Bitcoin
- Custody
- Investment
- Financial Services
website: https://www.swanbitcoin.com
---
