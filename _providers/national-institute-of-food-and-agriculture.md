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
  href: https://artifacts.apis.io/national-institute-of-food-and-agriculture/security/national-institute-of-food-and-agriculture-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-institute-of-food-and-agriculture-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NIFA
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usda-nifa
- group: company
  title: ''
  type: Website
  url: https://www.nifa.usda.gov/
- group: start
  title: ''
  type: Portal
  url: https://www.nifa.usda.gov/data
created: '2024-12-03'
description: The National Institute of Food and Agriculture (NIFA) provides leadership and funding for programs that advance agriculture-related sciences. NIFA invests in and supports initiatives that ensure the long-term viability of agriculture, partnering with land-grant universities and the broader agricultural research community.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-institute-of-food-and-agriculture.png
layout: provider
modified: '2026-04-28'
name: National Institute of Food and Agriculture
nav: Providers
network: true
overview: 'National Institute of Food and Agriculture is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Federal Government, Food, and Research.


  National Institute of Food and Agriculture''s developer surface includes developer portal and 4 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 13.3
      score: 4.4
      weight: 0.15
    base: 6.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.08
  coverage:
    artifact_dirs: 3
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 39.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/national-institute-of-food-and-agriculture/national-institute-of-food-and-agriculture-2026-06-20T190026.png
security:
- kind: domain-security
  name: National Institute of Food and Agriculture Domain Security
  slug: national-institute-of-food-and-agriculture-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: national-institute-of-food-and-agriculture
tags:
- Agriculture
- Federal Government
- Food
- Research
website: https://www.nifa.usda.gov/
---
