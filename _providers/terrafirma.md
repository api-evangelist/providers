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
  type: BlogRSS
  url: https://terrafirma.inc/feed/
- group: auth
  href: https://artifacts.apis.io/terrafirma/security/terrafirma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terrafirma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://terrafirma.inc/
- group: operate
  title: ''
  type: Support
  url: https://terrafirma.inc/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terrafirma.inc/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://terrafirma.inc/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/terrafirma/terms/terrafirma-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/terrafirma-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/terrafirma/privacy/terrafirma-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/terrafirma-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/terrafirma/eligibility/terrafirma-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/terrafirma-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/terrafirma/ai-preferences/terrafirma-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/terrafirma-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/terrafirma/data-license/terrafirma-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/terrafirma-data-license.yml
created: '2026-07-17'
description: TerraFirma, Inc. is a construction technology and physical-AI company building the robotic infrastructure stack for modern heavy-civil construction. Founded in 2024 by former SpaceX engineers and based in Austin, Texas, it combines AI-enabled pre-construction software (Mission Planner), a remote command-and-control center (Mission Control), and retrofitted semi-autonomous heavy machinery — excavators, bulldozers, loaders, graders and rollers operated autonomously, remotely, or traditionally. The company raised roughly $115M including a $100M Series A led by Kleiner Perkins with Bain Capital Ventures. TerraFirma publishes no public developer/API surface as of this enrichment pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/terrafirma.png
layout: provider
modified: '2026-10-06'
name: TerraFirma
nav: Providers
network: true
overview: 'TerraFirma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Physical AI, Robotics, Construction, and Autonomous Systems.


  TerraFirma''s developer surface includes support and 10 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.48
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/terrafirma/terrafirma-2026-09-02T163153.png
security:
- kind: domain-security
  name: TerraFirma Domain Security
  slug: terrafirma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: terrafirma
tags:
- Company
- Physical AI
- Robotics
- Construction
- Autonomous Systems
- Construction Technology
- Heavy Equipment
website: https://terrafirma.inc/
---
