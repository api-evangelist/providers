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
- group: agent
  href: https://artifacts.apis.io/bodylab-lol/well-known/bodylab-lol-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bodylab-lol-well-known.yml
- group: other
  href: https://artifacts.apis.io/bodylab-lol/hosts/bodylab-lol-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bodylab-lol-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bodylab.lol/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bodylab.lol/privacy
- group: start
  title: ''
  type: Login
  url: https://bodylab.lol/login
- group: auth
  href: https://artifacts.apis.io/bodylab-lol/security/bodylab-lol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bodylab-lol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bodylab.lol/
- group: commercial
  href: https://artifacts.apis.io/bodylab-lol/terms/bodylab-lol-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bodylab-lol-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bodylab-lol/privacy/bodylab-lol-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bodylab-lol-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bodylab-lol/eligibility/bodylab-lol-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bodylab-lol-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bodylab-lol/ai-preferences/bodylab-lol-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bodylab-lol-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bodylab-lol/data-license/bodylab-lol-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bodylab-lol-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discoverable at the API host.
  evidence:
  - status: 0
    url: https://api.bodylab.lol/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Body Lab provides a web‑based platform that reads your training load and morning recovery to prescribe one daily workout. It balances strength and endurance for long‑term performance, offering free access with metric‑backed recommendations. The service targets cyclists, runners, hikers and lifters, emphasizing data‑driven training and transparent performance metrics.
image: https://bodylab.lol/opengraph-image?34d8015f90ca75d2
layout: provider
modified: '2026-11-02'
name: Body Lab
nav: Providers
network: true
overview: Body Lab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Health, Training, Free, and Company.
random_paper: 25
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 13.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.36
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Body Lab Domain Security
  slug: bodylab-lol-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bodylab-lol
tags:
- Fitness
- Health
- Training
- Free
- Company
website: https://bodylab.lol/
---
