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
  type: Blog
  url: https://novotech-cro.com/articles
- group: auth
  href: https://artifacts.apis.io/novotech/security/novotech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novotech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://novotech-cro.com
created: '2026-07-17'
description: Novotech is a global full-service Contract Research Organization (CRO) that partners with biotech and pharmaceutical companies across every phase of clinical drug development. Its services span clinical operations and project management, patient recruitment and site selection, early-phase trials (notably in Australia), regulatory and medical consulting, biometrics and data management, site management organization (SMO), and laboratory services. Novotech reports 4,450+ trials conducted across 7,260+ trial sites in 50+ countries, supporting 60+ drugs to market. Added to the API Evangelist network as a healthcare portfolio company of Hongshan; it publishes no public API, developer portal, or technical integration surface as of this enrichment pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/novotech.png
layout: provider
modified: '2026-10-06'
name: Novotech
nav: Providers
network: true
overview: 'Novotech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Contract Research Organization, Clinical Trials, and Clinical Research.


  Novotech''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 12.1
      score: 2.6
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.86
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/novotech/novotech-2026-08-07T185627.png
security:
- kind: domain-security
  name: Novotech Domain Security
  slug: novotech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: novotech
tags:
- Company
- Healthcare
- Contract Research Organization
- Clinical Trials
- Clinical Research
- Drug Development
- Biotechnology
- Biometrics
- Pharmaceuticals
website: https://novotech-cro.com
---
