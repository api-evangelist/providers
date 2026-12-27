---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
- group: agent
  href: https://artifacts.apis.io/tash/llms/tash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tash-llms.txt
- group: other
  href: https://artifacts.apis.io/tash/hosts/tash-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tash-hosts.yml
- group: other
  href: https://artifacts.apis.io/tash/vendors/tash-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tash-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tash/security/tash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tradetash.com/
- group: company
  title: ''
  type: Blog
  url: https://tradetash.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://tradetash.com/newsroom
- group: start
  title: ''
  type: SignUp
  url: https://tradetash.com/waitlist
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tradetash.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tradetash.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tash-cards/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/tradetash
created: '2026-12-24'
description: tash (Tash Cards Inc., New York City; Y Combinator S2026) is building an investment platform for graded sports and trading cards. It assembles professionally managed indexes and portfolios of investment-grade cards, such as the tash25 Index, so investors can own shares of the asset class while tash handles sourcing, verification, vaulting, insurance, reporting and eventual sale. The company is pursuing SEC qualification and runs a public waitlist; it publishes no public developer API.
image: https://tradetash.com/site/img/og-home.jpg
layout: provider
modified: '2026-12-24'
name: tash
nav: Providers
network: true
overview: 'tash is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading Cards, Collectibles, Investing, and Alternative Assets.


  tash''s developer surface includes engineering blog, signup flow, and 10 more developer resources.'
plans:
- name: tash Plans Pricing
  plan_count: 0
  slug: tash-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: tash Rate Limits
  slug: tash-rate-limits
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.89
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: tash Domain Security
  slug: tash-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tash
tags:
- Company
- Trading Cards
- Collectibles
- Investing
- Alternative Assets
- Fintech
- Consumer
website: https://tradetash.com/
---
