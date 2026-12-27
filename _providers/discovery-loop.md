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
- description: API for Discovery Loop platform providing endpoints to manage experiments and retrieve results.
  name: Discovery Loop API
  slug: discovery-loop-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/discovery-loop/hosts/discovery-loop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/discovery-loop-hosts.yml
- group: other
  href: https://artifacts.apis.io/discovery-loop/vendors/discovery-loop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/discovery-loop-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.discoveryloop.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.discoveryloop.com/privacy/
- group: auth
  href: https://artifacts.apis.io/discovery-loop/security/discovery-loop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/discovery-loop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.discoveryloop.com/
- group: commercial
  href: https://artifacts.apis.io/discovery-loop/terms/discovery-loop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/discovery-loop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/discovery-loop/privacy/discovery-loop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/discovery-loop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/discovery-loop/eligibility/discovery-loop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/discovery-loop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/discovery-loop/ai-preferences/discovery-loop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/discovery-loop-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/discovery-loop/data-license/discovery-loop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/discovery-loop-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered hosts.
  evidence:
  - status: 0
    url: https://api.discoveryloop.com/openapi.json
  - status: 0
    url: https://www.discoveryloop.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Discovery Loop builds AI-powered systems that automate the experimental loops of science and engineering, enabling continuous exploration and rapid iteration of research. By leveraging frontier AI models and large-scale compute, the platform proposes, runs, and learns from experiments, accelerating scientific discovery across domains.
image: https://www.discoveryloop.com/assets/share-image.png
layout: provider
modified: '2026-10-29'
name: Discovery Loop
nav: Providers
network: true
overview: Discovery Loop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Science, Automation, and Research.
random_paper: 31
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.18
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/discovery-loop/discovery-loop-2026-11-03T130754.png
security:
- kind: domain-security
  name: Discovery Loop Domain Security
  slug: discovery-loop-domain-security
  summary_line: TLSv1.3 · DMARC
slug: discovery-loop
tags:
- Company
- Artificial Intelligence
- Science
- Automation
- Research
website: https://www.discoveryloop.com/
---
