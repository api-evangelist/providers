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
  type: Website
  url: https://completeomics.com
- group: other
  title: ''
  type: Shop
  url: https://www.completeomics.com/shop/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.completeomics.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/completeomics/security/completeomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/completeomics-domain-security.yml
created: '2026-07-17'
description: Complete Omics is a Baltimore, Maryland based, CLIA- and CAP-accredited molecular diagnostics company building ultra-deep, clinically reproducible proteomics and multi-omics testing. Its Complete360 liquid- and tissue-biopsy platform and Valid-NEO companion-diagnostics platform apply AI-assisted analysis of high-dimensional biological data across oncology, neurology, cardiovascular, and immunology testing. The company holds 40+ global patents and 20+ top-tier journal publications. Complete Omics is a portfolio company of Qiming Venture Partners. No public developer API, documentation, or SDK surface exists at this time; this profile captures company identity and domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/completeomics.png
layout: provider
modified: '2026-07-18'
name: Complete Omics
nav: Providers
network: true
overview: Complete Omics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Molecular Diagnostics, Proteomics, Multiomics, and Genomics.
random_paper: 36
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.4
      facet: regulatory
      mean: 12.1
      score: 2.8
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.13
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/completeomics/completeomics-2026-07-25T210159.png
security:
- kind: domain-security
  name: Complete Omics Domain Security
  slug: completeomics-domain-security
  summary_line: DMARC
slug: completeomics
tags:
- Company
- Molecular Diagnostics
- Proteomics
- Multiomics
- Genomics
- Healthcare
- Life Sciences
- Oncology
- Companion Diagnostics
- Artificial Intelligence
website: https://completeomics.com
---
