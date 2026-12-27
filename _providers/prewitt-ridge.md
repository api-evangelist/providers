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
  href: https://artifacts.apis.io/prewitt-ridge/security/prewitt-ridge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prewitt-ridge-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/prewitt-ridge/well-known/prewitt-ridge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prewitt-ridge-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://sysgit.io/
- group: company
  title: ''
  type: Blog
  url: https://resources.sysgit.io/
- group: operate
  title: ''
  type: Support
  url: https://sysgit.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://sysgit.io/request-a-demo
created: '2026-07-17'
description: Prewitt Ridge builds SysGit, "the collaboration layer for complex hardware" — an enterprise platform that applies software development practices to systems engineering. SysGit provides Git-based version control for requirements and system models, Model-Based Systems Engineering (MBSE) workflows, AI-assisted systems engineering automation, and SysMLv2 compliance for open-standards adherence. The platform targets defense and aerospace teams, with customers including the US Air Force, GTRI, Leidos, and Anduril. Prewitt Ridge is a Techstars-backed company added to the API Evangelist network. As of this enrichment pass the company publishes no public API, SDK, developer documentation, or .well-known documents.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prewitt-ridge.png
layout: provider
modified: '2026-07-20'
name: Prewitt Ridge
nav: Providers
network: true
overview: 'Prewitt Ridge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Systems Engineering, MBSE, SysMLv2, and Hardware.


  Prewitt Ridge''s developer surface includes engineering blog, support, signup flow, and 3 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.41
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prewitt-ridge/prewitt-ridge-2026-09-02T151956.png
security:
- kind: domain-security
  name: Prewitt Ridge Domain Security
  slug: prewitt-ridge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prewitt-ridge
tags:
- Company
- Systems Engineering
- MBSE
- SysMLv2
- Hardware
- Requirements Management
- Defense
- Aerospace
- Version Control
- Developer Tools
website: https://sysgit.io/
---
