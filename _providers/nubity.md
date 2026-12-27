---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/nubity/security/nubity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nubity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nubity.com
- group: company
  title: ''
  type: Blog
  url: https://nubity.com/blogposts/
- group: operate
  title: ''
  type: Support
  url: https://nubity.com/contacts/
created: '2026-07-17'
description: Nubity is an AWS Premier Tier cloud consulting and managed services provider serving enterprises across Latin America, with operations in Mexico and Argentina. It helps organizations modernize legacy systems, migrate to and build cloud-native applications on AWS, deploy cloud contact centers and GenAI and business-intelligence solutions, run managed services and DevOps practices, apply Well-Architected cost optimization, and strengthen cloud security and business continuity. Nubity is a professional-services firm and does not publish a public API, developer portal, or SDKs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nubity.png
layout: provider
modified: '2026-07-20'
name: Nubity
nav: Providers
network: true
overview: 'Nubity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Amazon Web Services, Managed Service, and Consulting.


  Nubity''s developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 27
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
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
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
screenshot: https://apis.io/screenshots/nubity/nubity-2026-08-07T185718.png
security:
- kind: domain-security
  name: Nubity Domain Security
  slug: nubity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nubity
tags:
- Company
- Cloud
- Amazon Web Services
- Managed Service
- Consulting
- DevOps
- Cloud Migration
- Latin America
website: https://nubity.com
---
