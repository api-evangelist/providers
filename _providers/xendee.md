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
api_count: 1
apis:
- description: DISCOVER API is an add-on to Xendee DESIGN that lets customers connect their internal portfolio of sites to Xendee's API to model and compare a large number of potential microgrid and DER locations, a
  name: Xendee DISCOVER API
  slug: discover-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/xendee/plans/xendee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xendee-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/xendee/hosts/xendee-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xendee-hosts.yml
- group: other
  href: https://artifacts.apis.io/xendee/vendors/xendee-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xendee-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://xendee.com/developers
- group: auth
  href: https://artifacts.apis.io/xendee/security/xendee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xendee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xendee.com/
- group: docs
  title: DISCOVER API (Multi-Site Screening) product page
  type: Documentation
  url: https://xendee.com/discover
- group: commercial
  title: ''
  type: Pricing
  url: https://xendee.com/pricing/design
- group: company
  title: ''
  type: Blog
  url: https://xendee.com/insights
- group: operate
  title: ''
  type: Support
  url: https://xendee.com/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://xendee.com/faq
- group: start
  title: ''
  type: Login
  url: https://app.xendee.com/Account/SignIn
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xendee.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xendee.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xendee-corporation/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/xendee
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@xendee/videos
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/xendee
coverage:
  checked: '2026-12-25'
  detail: Xendee markets DISCOVER as an API add-on to DESIGN Platinum/Enterprise plans behind a "Schedule Your Demo" form; xendee.com/discover and /developers (an EPC customer-segment page, not a developer portal) publish no API reference, base URL or spec, the GitHub org xEndeE has no public repos, and the app.xendee.com swagger paths redirect to sign-in.
  evidence:
  - status: 200
    url: https://xendee.com/discover
  - status: 200
    url: https://xendee.com/developers
  - status: 200
    url: https://xendee.com/pricing/design
  - status: 302
    url: https://app.xendee.com/swagger/v1/swagger.json
  - status: 403
    url: https://xendee.com/mcp
  reason: sales-gate
  state: gated
created: '2026-12-25'
description: Xendee Corporation builds a cloud microgrid design and operation platform for distributed energy resources. Its DESIGN engineering software models and optimizes the feasibility, sizing and financials of microgrids, EV fast-charging and data-center power projects; DISCOVER is an API add-on for multi-site DER portfolio screening at scale; and OPERATE is an AI predictive controller for running installed systems. Xendee also offers modeling services, Xendee University training and free design tools.
image: https://xendee.com/hubfs/Xendee-Featured-Image-Home.jpg
layout: provider
modified: '2026-12-25'
name: Xendee
nav: Providers
network: true
overview: 'Xendee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Microgrids, Distributed Energy Resources, and EV Charging.


  Xendee''s developer surface includes documentation, pricing, engineering blog, support, FAQ, YouTube channel, and 12 more developer resources.'
plans:
- name: Xendee Plans Pricing
  plan_count: 3
  slug: xendee-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Xendee Rate Limits
  slug: xendee-rate-limits
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 23.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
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
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xendee Domain Security
  slug: xendee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xendee
tags:
- Company
- Energy
- Microgrids
- Distributed Energy Resources
- EV Charging
- Optimization
- Energy Modeling
website: https://xendee.com/
---
