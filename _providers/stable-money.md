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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/stable-money/hosts/stable-money-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stable-money-hosts.yml
- group: build
  href: https://artifacts.apis.io/stable-money/integrations/stable-money-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stable-money-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/stable-money/vendors/stable-money-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stable-money-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stable-money/security/stable-money-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stable-money-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stablemoney.in/
- group: company
  title: ''
  type: Blog
  url: https://stablemoney.in/blog
- group: company
  title: ''
  type: Newsroom
  url: https://stablemoney.in/press
- group: company
  title: ''
  type: AboutUs
  url: https://stablemoney.in/about-us
- group: operate
  title: ''
  type: Support
  url: https://stablemoney.in/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stablemoney.in/compliance/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stablemoney.in/compliance/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://stablemoney.in/security/security-at-stablemoney
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stable-money/
- group: other
  title: ''
  type: X
  url: https://x.com/StableMoney_
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Stable_Money
coverage:
  checked: '2026-12-23'
  detail: stablemoney.in is a consumer FD/bond investing app whose only partner offering is a referral-link program (stablemoney.in/partner-with-us); it publishes no API docs, llms.txt or contract (/developers and /llms.txt 404), and api.stablemoney.in, seen only by inference, is a private app backend answering 401 at its root with no published discovery document.
  evidence:
  - status: 200
    url: https://stablemoney.in/
  - status: 404
    url: https://stablemoney.in/developers
  - status: 404
    url: https://stablemoney.in/llms.txt
  - status: 401
    url: https://api.stablemoney.in/
  - status: 404
    url: https://github.com/stablemoney
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Stable Money is a Bangalore, India based consumer investing platform, operated by Stable-Alpha Technologies Pvt. Ltd. and Stable Finserv Private Limited, that lets retail investors compare and book high-yield fixed deposits and recurring deposits across banks and NBFCs, invest in bonds, apply for FD-backed secured credit cards, and distribute mutual funds (AMFI-registered) through its mobile app and website. It is backed by Lightspeed Venture Partners. No public developer API, documentation or developer portal was found on its website.
image: https://assets.stablemoney.in/web-frontend/sm-og-twitter-image.png
layout: provider
modified: '2026-12-23'
name: Stable Money
nav: Providers
network: true
overview: 'Stable Money is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Fixed Deposits, Bonds, and Investing.


  Stable Money''s developer surface includes engineering blog, support, YouTube channel, and 12 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 19.5
      score: 15.9
      weight: 0.15
    base: 11.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.5
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 9.5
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
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stable Money Domain Security
  slug: stable-money-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: stable-money
tags:
- Company
- Fintech
- Fixed Deposits
- Bonds
- Investing
- Credit Cards
- India
website: https://stablemoney.in/
---
