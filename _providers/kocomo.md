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
api_count: 1
apis:
- description: Kocomo provides a marketplace for co‑ownership of vacation homes, but no public machine‑readable API contract was found.
  name: Kocomo API
  slug: kocomo-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/kocomo/hosts/kocomo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kocomo-hosts.yml
- group: other
  href: https://artifacts.apis.io/kocomo/vendors/kocomo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kocomo-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.kocomo.com/news
- group: auth
  href: https://artifacts.apis.io/kocomo/security/kocomo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kocomo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kocomo.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.kocomo.com/learn
- group: docs
  title: ''
  type: APIReference
  url: https://www.kocomo.com/guides
- group: company
  title: ''
  type: Blog
  url: https://www.kocomo.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kocomo.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kocomo.com/terms-of-use
coverage:
  checked: '2026-12-05'
  detail: The provider's documentation pages are rendered via JavaScript and contain no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.kocomo.com/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: Kocomo operates a co‑ownership marketplace for vacation homes, offering a comprehensive platform where users can compare, learn about, and purchase fractional ownership of high‑end properties worldwide. The site provides detailed listings across dozens of international destinations, guides on the co‑ownership model, and tools to help buyers understand legal and financial aspects of shared property ownership.
image: https://cdn.prod.website-files.com/648b3a9d3e57444f7507c507/655fd042dddfb98d7795dc2b_share.jpg
layout: provider
modified: '2026-12-05'
name: Kocomo
nav: Providers
network: true
overview: 'Kocomo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Co-Ownership, Vacation Homes, Real Estate, and Marketplace.


  Kocomo''s developer surface includes documentation, API reference, engineering blog, and 7 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kocomo/kocomo-2026-12-08T223206.png
security:
- kind: domain-security
  name: Kocomo Domain Security
  slug: kocomo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kocomo
tags:
- Company
- Co-Ownership
- Vacation Homes
- Real Estate
- Marketplace
website: https://www.kocomo.com
---
