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
api_count: 1
apis:
- description: Acrivon Therapeutics does not expose a public API; no machine‑readable specification was found on its website or developer portal.
  name: Acrivon API
  slug: acrivon-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/acrivon-therapeutics/hosts/acrivon-therapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/acrivon-therapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/acrivon-therapeutics/vendors/acrivon-therapeutics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/acrivon-therapeutics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://acrivon.com/terms-of-use/
- group: auth
  href: https://artifacts.apis.io/acrivon-therapeutics/security/acrivon-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acrivon-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acrivon.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://acrivon.com/privacy-statement/
- group: commercial
  href: https://artifacts.apis.io/acrivon-therapeutics/terms/acrivon-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acrivon-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acrivon-therapeutics/privacy/acrivon-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acrivon-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acrivon-therapeutics/eligibility/acrivon-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acrivon-therapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/acrivon-therapeutics/data-license/acrivon-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/acrivon-therapeutics-data-license.yml
created: '2026-10-22'
description: Acrivon Therapeutics is a clinical‑stage oncology company leveraging its proprietary Acrivon Predictive Precision Proteomics (AP3) platform to develop targeted therapies. The company focuses on precision medicine, creating companion diagnostics and drug candidates such as ACR‑368 (prexasertib), ACR‑2316, and ACR‑7280, aiming to improve patient outcomes across diverse tumor alterations.
layout: provider
modified: '2026-10-22'
name: Acrivon Therapeutics
nav: Providers
network: true
overview: Acrivon Therapeutics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Oncology, Biotechnology, Precision Medicine, and Therapeutics.
random_paper: 16
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.66
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/acrivon-therapeutics/acrivon-therapeutics-2026-11-03T120208.png
security:
- kind: domain-security
  name: Acrivon Therapeutics Domain Security
  slug: acrivon-therapeutics-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: acrivon-therapeutics
tags:
- Company
- Oncology
- Biotechnology
- Precision Medicine
- Therapeutics
website: https://acrivon.com
---
