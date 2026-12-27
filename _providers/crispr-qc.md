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
- group: other
  href: https://artifacts.apis.io/crispr-qc/hosts/crispr-qc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crispr-qc-hosts.yml
- group: other
  href: https://artifacts.apis.io/crispr-qc/vendors/crispr-qc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crispr-qc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crisprqc.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crisprqc.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://crisprqc.com/category/news/
- group: auth
  href: https://artifacts.apis.io/crispr-qc/security/crispr-qc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crispr-qc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crisprqc.com/
- group: commercial
  href: https://artifacts.apis.io/crispr-qc/terms/crispr-qc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crispr-qc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crispr-qc/privacy/crispr-qc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crispr-qc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crispr-qc/eligibility/crispr-qc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crispr-qc-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/crispr-qc/data-license/crispr-qc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crispr-qc-data-license.yml
coverage:
  checked: '2026-10-11'
  detail: The company website provides no developer program or API documentation.
  evidence:
  - status: 200
    url: https://crisprqc.com/
  reason: no-developer-program
  state: none
created: '2026-10-11'
description: CRISPR QC provides a CRISPR Analytics Platform delivering real‑time kinetic insights into gene‑editing workflows. Their services enable researchers to quantify RNP formation, DNA target binding, and cleavage efficiency, helping optimize guide design, enzyme selection, and process parameters across discovery to manufacturing. By offering detailed kinetic data, CRISPR QC accelerates decision‑making, reduces costly trial‑and‑error, and improves reproducibility for biotech and synthetic biology applications.
layout: provider
modified: '2026-10-11'
name: CRISPR QC
nav: Providers
network: true
overview: CRISPR QC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Gene Editing, Analytics, and Platform.
random_paper: 36
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.1
  coverage:
    artifact_dirs: 12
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
  previous_composite: 5.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crispr-qc/crispr-qc-2026-11-03T125618.png
security:
- kind: domain-security
  name: CRISPR QC Domain Security
  slug: crispr-qc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: crispr-qc
tags:
- Company
- Biotechnology
- Gene Editing
- Analytics
- Platform
website: https://crisprqc.com/
---
