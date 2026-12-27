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
- group: commercial
  href: https://artifacts.apis.io/salt/plans/salt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salt-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/salt/hosts/salt-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/salt-hosts.yml
- group: other
  href: https://artifacts.apis.io/salt/vendors/salt-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/salt-vendors.yml
- group: build
  href: https://artifacts.apis.io/salt/packages/salt-packages.yml
  title: ''
  type: SDKs
  url: packages/salt-packages.yml
- group: build
  href: https://artifacts.apis.io/salt/packages/salt-packages.yml
  title: ''
  type: Packages
  url: packages/salt-packages.yml
- group: auth
  href: https://artifacts.apis.io/salt/security/salt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.salt.pe/
- group: company
  title: ''
  type: Blog
  url: https://www.salt.pe/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.salt.pe/media
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.salt.pe/faq
- group: company
  title: ''
  type: Careers
  url: https://www.salt.pe/careers
- group: start
  title: ''
  type: SignUp
  url: https://app.salt.pe/signup
- group: start
  title: ''
  type: Login
  url: https://app.salt.pe/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salt.pe/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salt.pe/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/saltpe/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/saltpe_
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@salt_pe/featured
coverage:
  detail: SALT's site (www.salt.pe, 83KB homepage, 20-URL sitemap) never mentions an API or developer docs, /developers and /api redirect to its 404 page, and contract discovery on salt.pe, www.salt.pe, app.salt.pe and api.salt.pe found no OpenAPI, AsyncAPI, GraphQL or MCP surface; the product is the app.salt.pe customer dashboard.
  evidence:
  - status: 200
    url: https://www.salt.pe/
  - status: 200
    url: https://www.salt.pe/sitemap.xml
  - status: 301
    url: https://www.salt.pe/developers
  - status: 200
    url: https://salt.pe
  - status: 200
    url: https://app.salt.pe/signup
  - status: 200
    url: https://www.salt.pe/faq
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: SALT (salt.pe) is an Indian fintech startup, operated by Poziom Ventures Pvt. Ltd. and backed by Y Combinator, that helps businesses receive international payments at competitive exchange rates and handle the associated compliance. Founded in 2020 by Ankit Parashar and Udita Pal, it offers Live Inward Remittance for receiving foreign payments from merchants and individuals, and Table Salt (beta) for the legal and finance processes of foreign (FDI) fundraising, serving agencies, freelancers, startups, consultants and online sellers.
image: https://www.salt.pe/favicon.ico
layout: provider
modified: '2026-12-23'
name: SALT
nav: Providers
network: true
overview: 'SALT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Cross-Border Payments, and Remittances.


  SALT''s developer surface includes engineering blog, signup flow, YouTube channel, and 15 more developer resources.'
plans:
- name: SALT Plans Pricing
  plan_count: 1
  slug: salt-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: SALT Rate Limits
  slug: salt-rate-limits
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 16.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.99
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 50.0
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
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SALT Domain Security
  slug: salt-domain-security
  summary_line: TLSv1.3 · DMARC
slug: salt
tags:
- Company
- Fintech
- Payments
- Cross-Border Payments
- Remittances
- Compliance
- India
website: https://www.salt.pe/
---
