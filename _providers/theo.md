---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/theo/vendors/theo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/theo-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/theo/plans/theo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/theo-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/theo/hosts/theo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/theo-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://app.mytheo.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.zendesk.com/documentation/conversations/getting-started/key-concepts
- group: docs
  title: ''
  type: Documentation
  url: https://developer.zendesk.com/
- group: auth
  href: https://artifacts.apis.io/theo/security/theo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mytheo.com/
- group: company
  title: ''
  type: About
  url: https://mytheo.com/about-us/
- group: commercial
  title: ''
  type: Pricing
  url: https://mytheo.com/our-pricing-plans/
- group: company
  title: ''
  type: Blog
  url: https://mytheo.com/resource-center.html
- group: operate
  title: ''
  type: Support
  url: https://mytheo.zendesk.com/hc/en-us/requests/new
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mytheo.com/terms-n-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mytheo.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/theo-inc./
- group: company
  title: ''
  type: Twitter
  url: https://x.com/sftheo
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/theo
created: '2026-12-23'
description: Theo, Inc. is a San Francisco real estate software company behind myTheo, a mobile and web platform that puts residential real estate agents and their buyers and sellers in one place. It offers MLS-grade property data, in-app chat between agents and clients, shareable property reports, synchronized property notes, saved searches and tour planning across devices, and it is sold to agents and Northern California brokerages as SaaS subscription plans. The company was founded by real estate agents. No public developer API, documentation or developer portal was found on its site.
image: https://mytheo.com/wp-content/themes/mytheo/images/logo_footer.png
layout: provider
modified: '2026-12-23'
name: Theo
nav: Providers
network: true
overview: 'Theo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Residential Real Estate, and Mobile.


  Theo''s developer surface includes getting-started guide, documentation, pricing, engineering blog, support, and 12 more developer resources.'
plans:
- name: Theo Plans Pricing
  plan_count: 1
  slug: theo-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Theo Rate Limits
  slug: theo-rate-limits
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 21.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.88
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Theo Domain Security
  slug: theo-domain-security
  summary_line: TLSv1.2 · DMARC
slug: theo
tags:
- Company
- Real Estate
- PropTech
- Residential Real Estate
- Mobile
- Software-as-a-Service
- MLS
website: https://mytheo.com/
---
