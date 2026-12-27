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
api_count: 1
apis:
- description: API documentation hosted on Glint Pay support site, covering endpoints for the Glint Pay platform.
  name: Glint Pay API
  slug: glint-pay-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/glint-pay/well-known/glint-pay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glint-pay-well-known.yml
- group: other
  href: https://artifacts.apis.io/glint-pay/hosts/glint-pay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glint-pay-hosts.yml
- group: other
  href: https://artifacts.apis.io/glint-pay/vendors/glint-pay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glint-pay-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://glintpay.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.glintpay.com/hc/en-gb
- group: company
  title: ''
  type: Blog
  url: https://glintpay.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.glintpay.com/hc/en-us/categories/35938768626193-Getting-Started-with-Glint
- group: docs
  title: ''
  type: Documentation
  url: https://help.glintpay.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GlintPay
- group: auth
  href: https://artifacts.apis.io/glint-pay/security/glint-pay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glint-pay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glintpay.com/
coverage:
  checked: '2026-12-02'
  detail: Help site renders via JavaScript and blocks automated fetches, preventing retrieval of machine-readable API specs.
  evidence:
  - status: 403
    url: https://help.glintpay.com/hc/en-us
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Glint Pay offers access to physically allocated gold as a digital currency, allowing users to buy, save, spend, and share gold securely via the Glint app and Glint Mastercard. Regulated by the FCA for electronic money, it provides competitive market rates, fee transparency, and a secure vault in Switzerland. The platform includes features such as instant transfers, budgeting tools, and a blog with financial education.
image: https://a.storyblok.com/f/179399/2400x1256/ad28688fff/meta.png/m/1200x630/filters:quality(99)
layout: provider
modified: '2026-12-02'
name: Glint Pay
nav: Providers
network: true
overview: 'Glint Pay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Gold, Silver, Mastercard, and Electronic Money.


  Glint Pay''s developer surface includes support, engineering blog, getting-started guide, documentation, and 7 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.89
      facet: regulatory
      mean: 19.5
      score: 13.6
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.73
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glint-pay/glint-pay-2026-12-08T212459.png
security:
- kind: domain-security
  name: Glint Pay Domain Security
  slug: glint-pay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: glint-pay
tags:
- Payments
- Gold
- Silver
- Mastercard
- Electronic Money
- Asset‑backed Savings
website: https://glintpay.com/
---
