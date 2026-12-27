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
  href: https://artifacts.apis.io/ambagon-therapeutics/hosts/ambagon-therapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ambagon-therapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/ambagon-therapeutics/vendors/ambagon-therapeutics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ambagon-therapeutics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ambagontx.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ambagontx.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.ambagontx.com/news/
- group: auth
  href: https://artifacts.apis.io/ambagon-therapeutics/security/ambagon-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ambagon-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ambagontx.com/
- group: commercial
  href: https://artifacts.apis.io/ambagon-therapeutics/terms/ambagon-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ambagon-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ambagon-therapeutics/privacy/ambagon-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ambagon-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ambagon-therapeutics/eligibility/ambagon-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ambagon-therapeutics-eligibility.yml
coverage:
  checked: '2026-10-05'
  detail: No developer program or API documentation is publicly available.
  evidence:
  - status: 200
    url: https://www.ambagontx.com/
  reason: no-developer-program
  state: none
created: '2026-09-24'
description: Ambagon Therapeutics is a biotechnology company focused on developing novel therapeutics targeting metabolic and inflammatory diseases. The company aims to leverage advanced drug discovery platforms and collaborations to bring innovative treatments to patients. While currently a stub in the API Evangelist network, further profiling will uncover its API offerings and documentation.
image: https://www.ambagontx.com/wp-content/uploads/2021/12/yoast-ambagontx.jpg
layout: provider
modified: '2026-09-24'
name: Ambagon Therapeutics
nav: Providers
network: true
overview: Ambagon Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, Drug Discovery, and Metabolic Diseases.
random_paper: 27
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 9.9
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
screenshot: https://apis.io/screenshots/ambagon-therapeutics/ambagon-therapeutics-2026-11-03T120803.png
security:
- kind: domain-security
  name: Ambagon Therapeutics Domain Security
  slug: ambagon-therapeutics-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: ambagon-therapeutics
tags:
- Company
- Biotechnology
- Therapeutics
- Drug Discovery
- Metabolic Diseases
website: https://www.ambagontx.com/
---
