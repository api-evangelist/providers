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
  url: https://medeortx.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medeortx.com/privacy-policy.php
- group: company
  title: ''
  type: News
  url: https://medeortx.com/news.php
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/medeor-therapeutics/
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/medeor-therapeutics_stock/
- group: auth
  href: https://artifacts.apis.io/medeor-therapeutics/security/medeor-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medeor-therapeutics-domain-security.yml
- group: other
  href: https://artifacts.apis.io/medeor-therapeutics/privacy/medeor-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/medeor-therapeutics-privacy-policy.yml
coverage:
  checked: '2026-08-25'
  detail: medeortx.com serves a live homepage whose lead paragraph states Medeor has suspended operations and is seeking an acquirer to complete the BLA filing, leaving a clinical-trial archive site with no developer, API, or data surface of any kind.
  evidence:
  - status: 200
    url: https://medeortx.com/
  - status: 404
    url: https://medeortx.com/openapi.json
  - status: 404
    url: https://medeortx.com/llms.txt
  - status: 404
    url: https://medeortx.com/.well-known/api-catalog
  - status: 404
    url: https://github.com/medeortx
  reason: defunct
  state: none
created: '2026-08-25'
description: 'Medeor Therapeutics is a clinical-stage cellular immunotherapy company in San Mateo, California, developing MDR-101, a one-time cell therapy manufactured from a living kidney donor''s blood that induces mixed chimerism so HLA-matched transplant recipients can withdraw from lifelong immunosuppression while preserving graft function. The platform originated in roughly two decades of research at Stanford University led by Dr. Samuel Strober. The company completed a Phase 3 registration trial that exceeded its target success rate, and has since suspended operations and is seeking an acquirer to complete the BLA filing. Medeor is a therapeutics developer, not a software company: it publishes no developer portal, API, SDK, or machine-readable specification.'
layout: provider
modified: '2026-08-25'
name: Medeor Therapeutics
nav: Providers
network: true
overview: 'Medeor Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Cell Therapy, and Immunotherapy.


  Medeor Therapeutics'' developer surface includes product news and 6 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 7.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.97
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medeor-therapeutics/medeor-therapeutics-2026-09-02T150451.png
security:
- kind: domain-security
  name: Medeor Therapeutics Domain Security
  slug: medeor-therapeutics-domain-security
  summary_line: TLSv1.3
slug: medeor-therapeutics
tags:
- Company
- Biotechnology
- Life Sciences
- Cell Therapy
- Immunotherapy
- Organ Transplant
- Healthcare
- Clinical Trials
- Pharmaceuticals
website: https://medeortx.com/
---
