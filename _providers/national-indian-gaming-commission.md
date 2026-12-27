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
- group: auth
  href: https://artifacts.apis.io/national-indian-gaming-commission/security/national-indian-gaming-commission-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/national-indian-gaming-commission-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/national-indian-gaming-commission/security/national-indian-gaming-commission-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-indian-gaming-commission-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/national-indian-gaming-commission
- group: company
  title: ''
  type: Website
  url: https://www.nigc.gov/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.nigc.gov/contact-us
created: '2024-12-25'
description: The National Indian Gaming Commission (NIGC) is an independent federal regulatory agency that regulates gaming on Indian lands to protect tribal gaming as a means of generating revenue for tribal governments. The agency publishes online resources, public records, and gaming-related data through its website but does not currently expose a public web API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-indian-gaming-commission.png
layout: provider
modified: '2026-04-28'
name: National Indian Gaming Commission
nav: Providers
network: true
overview: National Indian Gaming Commission is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, Gaming, Regulations, and Tribal.
random_paper: 12
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 13.3
      score: 13.3
      weight: 0.15
    base: 5.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.17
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
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
    - north-america
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/national-indian-gaming-commission/national-indian-gaming-commission-2026-06-20T190023.png
security:
- kind: domain-security
  name: National Indian Gaming Commission Domain Security
  slug: national-indian-gaming-commission-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: National Indian Gaming Commission Vulnerability Disclosure
  slug: national-indian-gaming-commission-vulnerability-disclosure
  summary_line: Bugcrowd
slug: national-indian-gaming-commission
tags:
- Federal Government
- Gaming
- Regulations
- Tribal
website: https://www.nigc.gov/
---
