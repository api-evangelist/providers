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
- description: API documentation for Avenzo Therapeutics (no machine‑readable spec found)
  name: Avenzo Therapeutics API
  slug: avenzo-therapeutics-api
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://avenzotx.com/feed/
- group: design
  href: https://artifacts.apis.io/avenzo/conformance/avenzo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/avenzo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/avenzo/llms/avenzo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avenzo-llms.txt
- group: other
  href: https://artifacts.apis.io/avenzo/hosts/avenzo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avenzo-hosts.yml
- group: other
  href: https://artifacts.apis.io/avenzo/vendors/avenzo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/avenzo-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://avenzotx.com/news/
- group: auth
  href: https://artifacts.apis.io/avenzo/security/avenzo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avenzo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://avenzotx.com/
- group: company
  title: ''
  type: About
  url: https://avenzotx.com/about-us/
- group: docs
  title: ''
  type: Documentation
  url: https://avenzotx.com/pipeline-and-science/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://avenzotx.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://avenzotx.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/avenzo/terms/avenzo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/avenzo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/avenzo/privacy/avenzo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avenzo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/avenzo/eligibility/avenzo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/avenzo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/avenzo/ai-preferences/avenzo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/avenzo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/avenzo/data-license/avenzo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/avenzo-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://forgeglobal.com/avenzo_stock/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: Avenzo Therapeutics is a biotechnology company focused on developing next‑generation oncology therapies. The firm aims to transform cancer treatment through innovative drug development, targeting solid tumors with validated targets. It maintains a pipeline of clinical trials and scientific research, and engages investors and partners to advance its mission.
image: https://avenzotx.com/wp-content/uploads/avenzo-facebook-card-scaled.jpg
layout: provider
modified: '2026-10-06'
name: Avenzo Therapeutics
nav: Providers
network: true
overview: 'Avenzo Therapeutics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Oncology, Therapeutics, Clinical Trials, and Innovation.


  Avenzo Therapeutics'' developer surface includes documentation and 16 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 12.1
      score: 8.5
      weight: 0.15
    base: 15.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.79
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 14.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avenzo/avenzo-2026-10-11T101127.png
security:
- kind: domain-security
  name: Avenzo Therapeutics Domain Security
  slug: avenzo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: avenzo
tags:
- Biotechnology
- Oncology
- Therapeutics
- Clinical Trials
- Innovation
- Healthcare
website: https://avenzotx.com/
---
