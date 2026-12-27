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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.nbc.com/blog
- group: auth
  href: https://artifacts.apis.io/nbc/security/nbc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nbc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nbc/security/nbc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nbc-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nbcnews
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nationalbroadcastingcompany
- group: company
  title: ''
  type: Website
  url: https://www.nbc.com/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.nbcuniversal.com/
- group: other
  title: ''
  type: Advertising
  url: https://together.nbcuni.com/
created: '2026-05-05'
description: NBC (National Broadcasting Company) is a major American commercial broadcast television network and a subsidiary of Comcast through NBCUniversal. NBC produces news (NBC News, Today), entertainment, late-night, and sports programming (Sunday Night Football, Olympic Games). NBC and parent company NBCUniversal do not publish a public developer portal. Programmatic advertising APIs (NBCUniversal One Platform) and streaming partner integrations (Peacock) are offered only through direct sales relationships rather than self-serve developer signup.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nbc.png
layout: provider
modified: '2026-10-06'
name: NBC
nav: Providers
network: true
overview: 'NBC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Media, Broadcasting, Television, Entertainment, and Fortune 500.


  NBC''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 7.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.03
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nbc/nbc-2026-06-20T190110.png
security:
- kind: domain-security
  name: NBC Domain Security
  slug: nbc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NBC Vulnerability Disclosure
  slug: nbc-vulnerability-disclosure
  summary_line: no policy recorded
slug: nbc
tags:
- Media
- Broadcasting
- Television
- Entertainment
- Fortune 500
website: https://www.nbc.com/
---
