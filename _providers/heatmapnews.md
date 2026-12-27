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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is provided via the Guides section of the Heatmap News website.
  name: Heatmap News API
  slug: heatmap-news-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/heatmapnews/well-known/heatmapnews-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heatmapnews-well-known.yml
- group: other
  href: https://artifacts.apis.io/heatmapnews/hosts/heatmapnews-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heatmapnews-hosts.yml
- group: other
  href: https://artifacts.apis.io/heatmapnews/vendors/heatmapnews-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heatmapnews-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heatmap.news/terms-of-service-accessibility
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heatmap.news/privacy-statement
- group: start
  title: ''
  type: Login
  url: https://heatmap.news/core/users/login/facebook/
- group: docs
  title: ''
  type: Documentation
  url: https://heatmap.news/guides
- group: auth
  href: https://artifacts.apis.io/heatmapnews/security/heatmapnews-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heatmapnews-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heatmap.news
coverage:
  checked: '2026-12-03'
  detail: The provider’s documentation pages are HTML only and no OpenAPI/AsyncAPI/GraphQL spec was found (e.g., https://heatmap.news/openapi.json returned 404).
  evidence:
  - status: 404
    url: https://heatmap.news/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Heatmap News is a media outlet focused on climate change, delivering data-driven stories, visualizations, and analysis about the planet’s most pressing environmental challenges. The platform combines investigative journalism with interactive heatmaps and maps to illustrate trends, impacts, and policy responses, aiming to inform the public and empower action on climate issues.
image: https://assets.rbl.ms/33234501/origin.png
layout: provider
modified: '2026-12-03'
name: Heatmap News
nav: Providers
network: true
overview: 'Heatmap News is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Climate, Media, Journalism, Data Visualization, and Environment.


  Heatmap News'' developer surface includes documentation and 8 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.13
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Heatmap News Domain Security
  slug: heatmapnews-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: heatmapnews
tags:
- Climate
- Media
- Journalism
- Data Visualization
- Environment
website: https://heatmap.news
---
