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
  url: https://vial.com/updates/
- group: company
  title: ''
  type: BlogRSS
  url: https://vial.com/feed/
- group: auth
  href: https://artifacts.apis.io/vial/security/vial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vial.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vial.com/privacy-notice/
- group: other
  href: https://artifacts.apis.io/vial/privacy/vial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vial-privacy-policy.yml
created: '2026-07-17'
description: Vial is a next-generation biotech company advancing first and best-in-class biologics to treat unmet need in Immunology and Inflammation. The company pairs AI-driven drug discovery with automated, technology-enabled clinical trials, working across target discovery (identifying high-value therapeutic targets), molecule design (generating and optimizing molecular candidates), and experimental validation (high-throughput approaches to accelerate development). Its lead pipeline program is an IL-13 x TSLP bi-specific antibody in Phase 1. Vial was originally built as a tech-enabled contract research organization (CRO) focused on reimagining clinical trials, and was backed by General Catalyst. This profile is maintained in the API Evangelist network; as of this enrichment pass Vial publishes no public developer, API, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vial.png
layout: provider
modified: '2026-10-06'
name: Vial
nav: Providers
network: true
overview: 'Vial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Clinical Trials, and Drug Discovery.


  Vial''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.7
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vial/vial-2026-09-02T165842.png
security:
- kind: domain-security
  name: Vial Domain Security
  slug: vial-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vial
tags:
- Company
- Biotechnology
- Life Sciences
- Clinical Trials
- Drug Discovery
- Immunology
- Contract Research Organization
- Artificial Intelligence
website: https://vial.com
---
