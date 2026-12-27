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
  href: https://artifacts.apis.io/isengard-industries-inc/security/isengard-industries-inc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/isengard-industries-inc-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://isengardindustries.com/colophon.html
- group: auth
  href: https://artifacts.apis.io/isengard-industries-inc/security/isengard-industries-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/isengard-industries-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://isengardindustries.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/isengard-industries/
- group: auth
  href: https://artifacts.apis.io/isengard-industries-inc/well-known/isengard-industries-inc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/isengard-industries-inc-security.txt
- group: agent
  href: https://artifacts.apis.io/isengard-industries-inc/well-known/isengard-industries-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/isengard-industries-inc-well-known.yml
created: '2026-07-17'
description: 'Isengard Industries builds sovereign production capability for defense: the means for allied nations to manufacture precision-strike and counter-drone (counter-UAS) systems by the thousand, on their own soil, at a fraction of what traditional prime contractors charge. The company describes its approach as "Weapons of Mass Production." Founded in 2026 and part of Y Combinator''s Summer 2026 batch, it is led by Francisco Serra-Martins (previously co-founder/CEO of Terminal Autonomy) and James Tennant (former Australian Army officer), and is headquartered in San Francisco. As a hardware and defense-manufacturing company it does not currently publish a public developer API, SDKs, or API documentation; this profile captures its public identity and security surface for the API Evangelist network.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/isengard-industries-inc.png
layout: provider
modified: '2026-07-19'
name: Isengard Industries
nav: Providers
network: true
overview: Isengard Industries is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Counter-UAS, Counter-Drone, and Autonomous Systems.
random_paper: 27
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 6.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.34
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/isengard-industries-inc/isengard-industries-inc-2026-07-25T222940.png
security:
- kind: domain-security
  name: Isengard Industries Domain Security
  slug: isengard-industries-inc-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Isengard Industries Vulnerability Disclosure
  slug: isengard-industries-inc-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: isengard-industries-inc
tags:
- Company
- Defense
- Counter-UAS
- Counter-Drone
- Autonomous Systems
- Manufacturing
- Aerospace
- Y Combinator
website: https://isengardindustries.com/
---
