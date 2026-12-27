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
  href: https://artifacts.apis.io/itac-software/security/itac-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itac-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.itacsoftware.com/
- group: company
  title: ''
  type: Blog
  url: https://www.itacsoftware.com/en/media/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.durr.com/en/data-protection
created: '2026-07-17'
description: iTAC Software AG is an independent company of the Duerr Group and a leading provider of Manufacturing Execution System (MES) and Manufacturing Operations Management (MOM) software for discrete manufacturing. Its iTAC.MOM.Suite delivers production control, end-to-end traceability, quality management, and AI-supported analytics that help automotive, electronics, and medical-technology manufacturers implement Industry 4.0 and smart-factory operations. iTAC does not publish a public developer API, developer portal, or SDKs; system integration is delivered through the MOM platform's IoT and connectivity layers as part of a project engagement.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/itac-software.png
layout: provider
modified: '2026-07-19'
name: iTAC Software
nav: Providers
network: true
overview: 'iTAC Software is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Manufacturing, MES, and MOM.


  iTAC Software''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.77
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/itac-software/itac-software-2026-07-25T222956.png
security:
- kind: domain-security
  name: iTAC Software Domain Security
  slug: itac-software-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: itac-software
tags:
- Company
- Software-as-a-Service
- Manufacturing
- MES
- MOM
- Industry 4.0
- Smart Factory
- IoT
- Automotive
- Electronics
- Traceability
website: https://www.itacsoftware.com/
---
