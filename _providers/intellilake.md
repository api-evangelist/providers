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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.intellilake.com/blog/
- group: auth
  href: https://artifacts.apis.io/intellilake/security/intellilake-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intellilake-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intellilake.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intellilake.com/privacy
- group: other
  href: https://artifacts.apis.io/intellilake/privacy/intellilake-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/intellilake-privacy-policy.yml
created: '2026-07-17'
description: Intellilake is an early-stage company backed by Anthemis and surfaced in the API Evangelist network as a portfolio lead. Its public presence at intellilake.com is currently a placeholder landing page with a corporate contact address and a published privacy policy; the site references online services that require user accounts and login, affiliates, and third-party service providers, but as of this enrichment pass it publishes no developer portal, API documentation, OpenAPI, SDKs, or other machine-readable API surface. This profile remains a lead awaiting a public API before deeper enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/intellilake.png
layout: provider
modified: '2026-10-06'
name: Intellilake
nav: Providers
network: true
overview: 'Intellilake is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Anthemis, and Portfolio.


  Intellilake''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 6.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.57
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intellilake/intellilake-2026-07-25T222647.png
security:
- kind: domain-security
  name: Intellilake Domain Security
  slug: intellilake-domain-security
  summary_line: TLSv1.3 · DMARC
slug: intellilake
tags:
- Company
- Anthemis
- Portfolio
website: https://intellilake.com
---
