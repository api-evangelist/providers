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
  href: https://artifacts.apis.io/reworld-media/hosts/reworld-media-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reworld-media-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.reworldmedia.com/en/news/press-releases/2020-annual-results-18456.html
- group: auth
  href: https://artifacts.apis.io/reworld-media/security/reworld-media-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reworld-media-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reworldmedia.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reworldmedia.com/mentions-legales/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reworldmedia.com/politique-de-confidentialite
coverage:
  checked: '2026-11-24'
  detail: reworldmedia.com is a corporate/investor site for a magazine and ad-tech group with no developer docs, llms.txt (404) or published contract, and api.reworldmedia.com did not answer.
  evidence:
  - status: 200
    url: https://www.reworldmedia.com/
  - status: 404
    url: https://www.reworldmedia.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Reworld Media is a French media group (Reworld Media - Leading Media Group) publishing a portfolio of print and digital magazine brands and operating digital advertising and performance-marketing businesses. Its corporate site reworldmedia.com covers the group, news and investor information; no public developer program, API documentation or machine-readable contract was found on its hosts.
image: https://www.reworldmedia.com/wp-content/uploads/2020/03/quote-1.png
layout: provider
modified: '2026-11-24'
name: Reworld Media
nav: Providers
network: true
overview: Reworld Media is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Publishing, Magazines, and Digital Advertising.
random_paper: 4
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.58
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance: null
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
security:
- kind: domain-security
  name: Reworld Media Domain Security
  slug: reworld-media-domain-security
  summary_line: TLSv1.3 · DMARC
slug: reworld-media
tags:
- Company
- Media
- Publishing
- Magazines
- Digital Advertising
- France
website: https://reworldmedia.com/
---
