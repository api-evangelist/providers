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
- group: company
  title: ''
  type: Blog
  url: https://sheroes.com/blog/
- group: auth
  href: https://artifacts.apis.io/sheroes/security/sheroes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sheroes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sheroes.com
created: '2026-07-17'
description: Sheroes is a women-only social network and community platform based in India, founded in 2014 by Sairee Chahal. It gives women a safe, moderated space to connect, ask questions anonymously, seek support, learn, and grow across communities spanning careers, health, relationships, parenting, entrepreneurship, and personal finance. The platform operates a mobile app and website, offers helpline and expert support, and has expanded into women-focused financial services (MahilaMoney). Sheroes was surfaced as a portfolio company of 500 Global and added to the API Evangelist network. As of this enrichment pass Sheroes exposes no public developer API, OpenAPI definition, developer portal, or documented event/webhook surface; the site is a fully client-side single-page application. This profile therefore captures the company identity plus a live domain-security probe of its public host.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sheroes.png
layout: provider
modified: '2026-10-06'
name: Sheroes
nav: Providers
network: true
overview: 'Sheroes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Community, Social Network, Women, and India.


  Sheroes'' developer surface includes engineering blog and 2 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.18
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sheroes/sheroes-2026-09-02T155142.png
security:
- kind: domain-security
  name: Sheroes Domain Security
  slug: sheroes-domain-security
  summary_line: TLSv1.3
slug: sheroes
tags:
- Company
- Community
- Social Network
- Women
- India
- Careers
- Financial Services
website: https://sheroes.com
---
