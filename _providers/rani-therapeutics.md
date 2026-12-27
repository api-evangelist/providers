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
  href: https://artifacts.apis.io/rani-therapeutics/security/rani-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rani-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ranitherapeutics.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ranitherapeutics.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/rani-therapeutics/privacy/rani-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rani-therapeutics-privacy-policy.yml
created: '2026-07-17'
description: Rani Therapeutics is a clinical-stage biotechnology company developing the RaniPill, an ingestible robotic capsule engineered to deliver biologic drugs orally in place of subcutaneous or intravenous injections. The platform aims to preserve injection-comparable bioavailability while removing the pain and adherence barriers of needle-based therapies across chronic and metabolic disease areas. Surfaced as a portfolio company of GV and added to the API Evangelist network; the company is a publicly traded life-sciences firm and does not currently publish a developer API, developer portal, or programmatic data surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rani-therapeutics.png
layout: provider
modified: '2026-07-20'
name: Rani Therapeutics
nav: Providers
network: true
overview: Rani Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Pharmaceuticals, and Drug Delivery.
random_paper: 8
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.15
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.2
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
screenshot: https://apis.io/screenshots/rani-therapeutics/rani-therapeutics-2026-09-02T152846.png
security:
- kind: domain-security
  name: Rani Therapeutics Domain Security
  slug: rani-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rani-therapeutics
tags:
- Company
- Life Sciences
- Biotechnology
- Pharmaceuticals
- Drug Delivery
- Biologics
- Clinical Stage
website: https://ranitherapeutics.com
---
