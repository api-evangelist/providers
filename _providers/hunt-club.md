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
  href: https://artifacts.apis.io/hunt-club/hosts/hunt-club-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hunt-club-hosts.yml
- group: other
  href: https://artifacts.apis.io/hunt-club/vendors/hunt-club-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hunt-club-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.huntclub.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.huntclub.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.huntclub.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.huntclub.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.huntclub.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/huntclub
- group: auth
  href: https://artifacts.apis.io/hunt-club/security/hunt-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hunt-club-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.huntclub.com
coverage:
  checked: '2026-12-04'
  detail: The provider's website contains only marketing content with no developer documentation or machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.huntclub.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Hunt Club is an executive search firm that partners with high‑growth venture‑backed and private‑equity‑backed companies to help them find senior talent. They specialize in recruiting for leadership, finance, product, and engineering roles, leveraging a network of trusted advisors and industry experts to source candidates that founders and investors already know and trust. The firm positions itself as a strategic talent partner for fast‑scaling organizations seeking to build high‑performing teams.
image: https://www.huntclub.com/hubfs/website%20share%20image%202.png
layout: provider
modified: '2026-12-03'
name: Hunt Club
nav: Providers
network: true
overview: 'Hunt Club is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Executive Search, Recruiting, and Talent Acquisition.


  Hunt Club''s developer surface includes getting-started guide, engineering blog, and 8 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.27
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 41.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hunt-club/hunt-club-2026-12-08T215451.png
security:
- kind: domain-security
  name: Hunt Club Domain Security
  slug: hunt-club-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hunt-club
tags:
- Company
- Executive Search
- Recruiting
- Talent Acquisition
website: https://www.huntclub.com
---
