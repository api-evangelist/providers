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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Niv-AI platform providing energy management and tokenization services.
  name: Niv-AI API
  slug: niv-ai-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/niv-ai/hosts/niv-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/niv-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/niv-ai/vendors/niv-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/niv-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/niv-ai/security/niv-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/niv-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://niv-ai.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://niv-ai.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://niv-ai.com/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/niv-ai/terms/niv-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/niv-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/niv-ai/privacy/niv-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/niv-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/niv-ai/eligibility/niv-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/niv-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/niv-ai/ai-preferences/niv-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/niv-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/niv-ai/data-license/niv-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/niv-ai-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://niv-ai.com/
  reason: no-developer-program
  state: none
created: '2026-10-18'
description: Niv-AI provides AI‑driven energy management solutions that monitor and orchestrate data‑center power usage in real time. By analyzing the electrical fingerprint of GPU workloads, Niv‑AI maximizes existing capacity, reduces over‑provisioning, and turns stranded power into tradable tokens. The platform combines high‑resolution sensor data with advanced software orchestration to deliver visibility, efficiency, and cost savings for modern AI compute facilities.
layout: provider
modified: '2026-10-18'
name: Niv-AI
nav: Providers
network: true
overview: Niv-AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Artificial Intelligence, Data Center, and Sustainability.
random_paper: 20
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 13.2
      score: 7.6
      weight: 0.15
    base: 11.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.9
  coverage:
    artifact_dirs: 13
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/niv-ai/niv-ai-2026-11-03T140232.png
security:
- kind: domain-security
  name: Niv-AI Domain Security
  slug: niv-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: niv-ai
tags:
- Company
- Energy
- Artificial Intelligence
- Data Center
- Sustainability
website: https://niv-ai.com/
---
