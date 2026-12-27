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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/believer/security/believer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/believer-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://believer.gg/feed/
- group: company
  title: Believer Company Website
  type: Website
  url: https://believer.gg
- group: company
  title: Believer Careers
  type: Careers
  url: https://believer.gg/jobs/
- group: company
  title: The Believer Company on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/the-believer-company/
- group: auth
  title: Domain Security Probe
  type: DomainSecurity
  url: https://raw.githubusercontent.com/api-evangelist/believer/refs/heads/main/security/believer-domain-security.yml
created: '2026-07-17'
description: The Believer Company (Believer) is a global games company headquartered in Los Angeles that develops and publishes player-focused interactive entertainment for players worldwide. Assembled from veterans behind titles such as Words With Friends, League of Legends, Destiny, and Plants vs. Zombies, and backed by a16z and Lightspeed Venture Partners, Believer builds next-generation game worlds with an emphasis on community, player investment, and immersive experiences. As of this profile, Believer publishes a company site and a careers surface but no public developer portal, API, documentation, or programmatic developer surface — so this entry carries company identity only, with no API artifacts to enrich.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/believer.png
layout: provider
modified: '2026-10-06'
name: Believer
nav: Providers
network: true
overview: Believer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Games, Gaming, Video Games, and Game Development.
random_paper: 6
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/believer/believer-2026-07-25T202709.png
security:
- kind: domain-security
  name: Believer Domain Security
  slug: believer-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: believer
tags:
- Company
- Games
- Gaming
- Video Games
- Game Development
- Los Angeles
website: https://believer.gg
---
