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
- group: auth
  href: https://artifacts.apis.io/philip-morris/security/philip-morris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/philip-morris-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/philipmorrisintl
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/insidepmi
- group: company
  title: ''
  type: Website
  url: https://www.philip-morris.com
description: Philip Morris International is a leading international tobacco company offering smoke-free products and combustible tobacco products to adult consumers around the world.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/philip-morris.png
layout: provider
modified: '2026-04-28'
name: Philip Morris International
nav: Providers
network: true
overview: Philip Morris International is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500.
press:
- date: ''
  title: Philip Morris exec says AI raises value of judgment
  url: https://www.stocktitan.net/news/PM/philip-morris-international-s-moira-gilchrist-positions-human-x7k8pwcbrfbm.html
- date: ''
  title: Philip Morris International Opens Dialogue on the Future of ...
  url: https://www.pmi.com/media-center/press-releases/press-details?newsId=29491
- date: ''
  title: Responsible use of artificial intelligence (AI)
  url: https://www.pmi.com/sustainability/responsible-ai
- date: ''
  title: Philip Morris International's Moira Gilchrist Positions ...
  url: https://www.pmi.com/investor-relations/press-releases-and-events/press-releases-overview/press-release-details?newsId=30046
- date: ''
  title: Philip Morris International Opens Dialogue on the Future of ...
  url: https://finance.yahoo.com/news/philip-morris-international-opens-dialogue-100300894.html
random_paper: 39
score:
  band: minimal
  composite: 1.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 3.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.28
  coverage:
    artifact_dirs: 7
    catalog_earned: 14.0
    catalog_earned_first_party: 0.0
    catalog_gap: 101.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 25.0
    operational_transparency: 4.8
  previous_composite: 1.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Philip Morris International Domain Security
  slug: philip-morris-domain-security
  summary_line: DMARC
slug: philip-morris
tags:
- Fortune 500
website: https://www.philip-morris.com
---
