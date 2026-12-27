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
  href: https://artifacts.apis.io/sianalyticsdcaf/hosts/sianalyticsdcaf-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sianalyticsdcaf-hosts.yml
- group: other
  href: https://artifacts.apis.io/sianalyticsdcaf/vendors/sianalyticsdcaf-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sianalyticsdcaf-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sianalyticsdcaf/security/sianalyticsdcaf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sianalyticsdcaf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://si-analytics.ai/en/
- group: company
  title: ''
  type: Blog
  url: https://blog.si-analytics.ai/
- group: company
  title: ''
  type: Newsroom
  url: https://si-analytics.ai/en/news?tab=News
- group: company
  title: ''
  type: Careers
  url: https://careers.si-analytics.ai
- group: start
  title: ''
  type: Login
  url: https://si-analytics.ai/en/partner-portal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://si-analytics.ai/en/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SIAnalytics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/si-analytics
coverage:
  checked: '2026-12-24'
  detail: si-analytics.ai sells its OVISION GEOINT platform to defense customers and has no developer portal, API reference or published contract; /docs and /developers return 404, the only gated page is a partner sign-in, and the 16 public GitHub repos are ML research code.
  evidence:
  - status: 404
    url: https://si-analytics.ai/docs
  - status: 404
    url: https://si-analytics.ai/developers
  - status: 200
    url: https://si-analytics.ai/en/partner-portal
  - status: 200
    url: https://api.github.com/orgs/SIAnalytics/repos?per_page=100
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: SI Analytics (SI Analytics Co., Ltd.) is a South Korean company that applies AI to satellite and aerial imagery (EO and SAR) for defense and security decision-making. Its integrated GEOINT operations platform, OVISION Intelligence, automates monitoring of areas of interest, target detection, super-resolution, identification, tracking and decision-support reporting, alongside individually deployable solutions such as SuperX, GFM (AI Pack), SAR2EO and the Global Insight analysis service. No public developer API or documentation is published; detailed product information sits behind a partner sign-in.
image: https://si-analytics.ai/assets/images/og-share.jpg
layout: provider
modified: '2026-12-24'
name: SI Analytics
nav: Providers
network: true
overview: 'SI Analytics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Satellite Imagery, Geospatial Intelligence, and Defense.


  SI Analytics'' developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: SI Analytics Plans Pricing
  plan_count: 0
  slug: sianalyticsdcaf-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: SI Analytics Rate Limits
  slug: sianalyticsdcaf-rate-limits
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 9.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.46
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SI Analytics Domain Security
  slug: sianalyticsdcaf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sianalyticsdcaf
tags:
- Company
- Artificial Intelligence
- Satellite Imagery
- Geospatial Intelligence
- Defense
- Earth Observation
- SAR
website: https://si-analytics.ai/en/
---
