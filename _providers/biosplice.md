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
  href: https://artifacts.apis.io/biosplice/hosts/biosplice-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biosplice-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://biosplice.com/news/default.aspx
- group: other
  title: ''
  type: Leadership
  url: https://biosplice.com/management/default.aspx
- group: auth
  href: https://artifacts.apis.io/biosplice/security/biosplice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biosplice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://biosplice.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://biosplice.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://biosplice.com/terms
- group: commercial
  href: https://artifacts.apis.io/biosplice/terms/biosplice-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/biosplice-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/biosplice/privacy/biosplice-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/biosplice-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/biosplice/eligibility/biosplice-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/biosplice-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/biosplice/data-license/biosplice-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/biosplice-data-license.yml
coverage:
  checked: '2026-09-28'
  detail: The provider's website offers documentation but no machine‑readable API specification was found.
  evidence:
  - status: 200
    url: https://biosplice.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-28'
description: Biosplice Therapeutics, Inc. is a biopharmaceutical company focused on developing disease-modifying therapies for osteoarthritis. Their lead investigational drug candidate, lorecivivint, aims to halt disease progression and improve joint function. The company provides extensive information about its programs, leadership, and scientific publications through its corporate website, offering resources for patients, researchers, and potential partners.
layout: provider
modified: '2026-09-28'
name: Biosplice
nav: Providers
network: true
overview: Biosplice is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharma, Osteoarthritis, Therapeutics, and Clinical Trials.
random_paper: 34
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.27
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Biosplice Domain Security
  slug: biosplice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: biosplice
tags:
- Company
- Biopharma
- Osteoarthritis
- Therapeutics
- Clinical Trials
website: https://biosplice.com/
---
