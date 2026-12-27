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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://mosaicmfg.com/resources/articles/
- group: company
  title: ''
  type: BlogRSS
  url: https://mosaicmfg.com/feed/
- group: company
  title: ''
  type: Website
  url: https://mosaicmfg.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.mosaicmfg.com/
- group: operate
  title: ''
  type: Support
  url: https://mosaicmfg.com/support/
- group: start
  title: ''
  type: SignUp
  url: https://canvas3d.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MosaicManufacturing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mosaicmfg.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mosaicmfg.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/mosaic-manufacturing/security/mosaic-manufacturing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mosaic-manufacturing-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mosaic-manufacturing/llms/mosaic-manufacturing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mosaic-manufacturing-llms.txt
- group: commercial
  href: https://artifacts.apis.io/mosaic-manufacturing/terms/mosaic-manufacturing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mosaic-manufacturing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mosaic-manufacturing/privacy/mosaic-manufacturing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mosaic-manufacturing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mosaic-manufacturing/eligibility/mosaic-manufacturing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mosaic-manufacturing-eligibility.yml
created: '2026-07-17'
description: Mosaic Manufacturing is a Toronto-based additive manufacturing company building automated, high-volume FFF 3D printing systems for factory-floor production of end-use polymer parts. Its flagship Array platform combines integrated robotics, intelligent scheduling software, and high-performance fused-filament-fabrication printers so manufacturers can cut part costs and run true production at scale. Mosaic also makes the Palette line of multi-material hardware and Canvas (canvas3d.io), a cloud/web software platform for file preparation, color/slice, print scheduling, and fleet management. As of this enrichment pass Mosaic publishes no public product API or OpenAPI-described developer surface; its developer-facing presence is the open-source MosaicManufacturing GitHub organization (3MF tooling, slicer post-processing, and firmware) plus a hosted support/knowledge-base portal.
image: https://canvas3d.io/canvas-logo-square.png
layout: provider
modified: '2026-10-06'
name: Mosaic Manufacturing
nav: Providers
network: true
overview: 'Mosaic Manufacturing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Printing, Manufacturing, Hardware, and Software.


  Mosaic Manufacturing''s developer surface includes engineering blog, documentation, support, signup flow, and 10 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mosaic-manufacturing/mosaic-manufacturing-2026-08-07T184317.png
security:
- kind: domain-security
  name: Mosaic Manufacturing Domain Security
  slug: mosaic-manufacturing-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mosaic-manufacturing
tags:
- Company
- 3D Printing
- Manufacturing
- Hardware
- Software
- Robotics
website: https://mosaicmfg.com/
---
