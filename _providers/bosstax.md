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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.bosstaxapp.com/blog-feed.xml
- group: company
  title: ''
  type: Website
  url: https://bosstaxapp.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bosstaxapp.com/payment-plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bosstaxapp.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bosstaxapp.com/user-policies/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.bosstaxapp.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.bosstaxapp.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.bosstaxapp.com/download
- group: auth
  href: https://artifacts.apis.io/bosstax/security/bosstax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bosstax-domain-security.yml
created: '2026-07-17'
description: BossTax is a mobile bookkeeping and tax-filing app for 1099 workers, freelancers, and independent contractors. Founded in 2022 and based in Stamford, Connecticut, BossTax lets self-employed users track expenses by photographing receipts, automatically categorize deductions, log expenses hands-free by voice, manage separate business banking, and file federal, state, and local taxes with a licensed tax professional for a single flat fee with no subscriptions. BossTax is an IRS-authorized Electronic Return Originator (ERO) and is backed by Bloomberg Beta and Boyd Street Ventures. The company ships iOS and Android consumer apps; it publishes no public developer API, documentation, or SDK surface at this time, so this profile tracks the company identity and public web properties in the API Evangelist network.
image: https://static.wixstatic.com/media/1abe77_1cdd9056f1c54d20877ab8d6219c68bd~mv2.jpg
layout: provider
modified: '2026-10-06'
name: BossTax
nav: Providers
network: true
overview: 'BossTax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tax, Bookkeeping, Fintech, and Freelancers.


  BossTax''s developer surface includes pricing, support, engineering blog, signup flow, and 5 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.96
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bosstax/bosstax-2026-07-25T203637.png
security:
- kind: domain-security
  name: BossTax Domain Security
  slug: bosstax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bosstax
tags:
- Company
- Tax
- Bookkeeping
- Fintech
- Freelancers
- Self-Employed
- Accounting
- Mobile App
website: https://bosstaxapp.com/
---
