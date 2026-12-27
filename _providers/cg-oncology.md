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
  href: https://artifacts.apis.io/cg-oncology/hosts/cg-oncology-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cg-oncology-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cg-oncology/security/cg-oncology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cg-oncology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cgoncology.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cgoncology.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cgoncology.com/terms-of-service/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.cgoncology.com
- group: commercial
  href: https://artifacts.apis.io/cg-oncology/terms/cg-oncology-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cg-oncology-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cg-oncology/privacy/cg-oncology-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cg-oncology-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cg-oncology/eligibility/cg-oncology-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cg-oncology-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cg-oncology/ai-preferences/cg-oncology-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cg-oncology-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cg-oncology/data-license/cg-oncology-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cg-oncology-data-license.yml
coverage:
  checked: '2026-10-08'
  detail: The company provides no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://cgoncology.com
  reason: no-developer-program
  state: none
created: '2026-10-07'
description: CG Oncology is a publicly traded biotechnology company focused on developing bladder‑sparing immunotherapies for non‑muscle invasive bladder cancer. The firm leverages oncolytic viral platforms to create novel treatments, maintains an active pipeline, and provides extensive investor information through its corporate site. It engages clinicians, patients, and investors with detailed scientific, clinical, and financial resources.
image: https://cgoncology.com/wp-content/uploads/2025/12/OG_Homepage.jpg
layout: provider
modified: '2026-10-07'
name: CG Oncology
nav: Providers
network: true
overview: CG Oncology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Oncology, Bladder Cancer, Immunotherapy, and Drug Development.
random_paper: 1
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.49
  coverage:
    artifact_dirs: 13
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cg-oncology/cg-oncology-2026-11-03T123744.png
security:
- kind: domain-security
  name: CG Oncology Domain Security
  slug: cg-oncology-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cg-oncology
tags:
- Oncology
- Bladder Cancer
- Immunotherapy
- Drug Development
website: https://cgoncology.com
---
