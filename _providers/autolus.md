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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/autolus/security/autolus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autolus-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/autolus/well-known/autolus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autolus-well-known.yml
- group: auth
  href: https://artifacts.apis.io/autolus/well-known/autolus-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/autolus-security.txt
- group: company
  title: ''
  type: Website
  url: https://www.autolus.com
created: '2026-07-17'
description: 'Autolus is a life-sciences (biopharmaceutical) company operating in the cell-therapy space, developing programmed / engineered T cell (CAR-T) therapies for cancer and other serious diseases. It was surfaced as a portfolio company of GV and added to the API Evangelist network for enrichment. As a clinical/commercial-stage biopharma, its public web presence (autolus.com) is a corporate marketing and investor-relations site rather than a developer platform: no public API, developer portal, API documentation, or OpenAPI surface was found during enrichment. The only machine-discoverable artifact is a minimal RFC 9116 security.txt.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/autolus.png
layout: provider
modified: '2026-07-18'
name: Autolus
nav: Providers
network: true
overview: Autolus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biopharmaceutical, Biotechnology, and Cell Therapy.
random_paper: 21
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 6.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.19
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
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autolus/autolus-2026-07-25T201826.png
security:
- kind: domain-security
  name: Autolus Domain Security
  slug: autolus-domain-security
  summary_line: TLSv1.3 · DMARC
slug: autolus
tags:
- Company
- Life Sciences
- Biopharmaceutical
- Biotechnology
- Cell Therapy
- Immunotherapy
- Oncology
- CAR-T
website: https://www.autolus.com
---
