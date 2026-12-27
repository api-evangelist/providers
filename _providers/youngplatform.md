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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/youngplatform/well-known/youngplatform-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/youngplatform-well-known.yml
- group: other
  href: https://artifacts.apis.io/youngplatform/hosts/youngplatform-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/youngplatform-hosts.yml
- group: other
  href: https://artifacts.apis.io/youngplatform/vendors/youngplatform-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/youngplatform-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://youngplatform.com/legal/terms-conditions-cash/
- group: operate
  title: ''
  type: Support
  url: https://support.youngplatform.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.youngplatform.com/
- group: start
  title: ''
  type: SignUp
  url: https://exchange.youngplatform.com/signup/
- group: auth
  title: ''
  type: Security
  url: https://youngplatform.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://youngplatform.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://youngplatform.com/legal/pricing-methodology/
- group: docs
  title: ''
  type: Documentation
  url: https://youngplatform.com/en/blog/tag/guides/
- group: company
  title: ''
  type: Blog
  url: https://youngplatform.com/blog/
- group: auth
  href: https://artifacts.apis.io/youngplatform/security/youngplatform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/youngplatform-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://youngplatform.com
coverage:
  checked: '2026-12-25'
  detail: No public API documentation or machine‑readable contract was found on youngplatform.com.
  evidence:
  - status: 404
    url: https://youngplatform.com/en/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Young Platform is a regulated crypto‑asset service provider offering a mobile app for buying, selling and managing cryptocurrencies and digital assets. It provides a crypto‑exchange, a payment card, staking, and DeFi services, all under EU MiCAR compliance. The platform targets retail users and businesses, emphasizing tax‑efficient crypto holdings, integrated banking features, and a token (YNG) for rewards and governance. Young Platform operates across multiple European jurisdictions and offers support in several languages.
image: https://youngplatform.com/share.jpg
layout: provider
modified: '2026-12-25'
name: Youngplatform
nav: Providers
network: true
overview: 'Youngplatform is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency Exchange, Payments, DeFi, Crypto Custody, and Business Treasury.


  Youngplatform''s developer surface includes support, signup flow, pricing, documentation, engineering blog, and 9 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 19.5
      score: 20.0
      weight: 0.15
    base: 18.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.49
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Youngplatform Domain Security
  slug: youngplatform-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: youngplatform
tags:
- Cryptocurrency Exchange
- Payments
- DeFi
- Crypto Custody
- Business Treasury
- Crypto Wallet
- Token Rewards
website: https://youngplatform.com
---
