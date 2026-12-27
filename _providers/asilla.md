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
- group: agent
  href: https://artifacts.apis.io/asilla/llms/asilla-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asilla-llms.txt
- group: other
  href: https://artifacts.apis.io/asilla/hosts/asilla-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asilla-hosts.yml
- group: other
  href: https://artifacts.apis.io/asilla/vendors/asilla-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asilla-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://en.asilla.com/termsofservice
- group: auth
  title: ''
  type: Security
  url: https://en.asilla.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://en.asilla.com/privacypolicy
- group: company
  title: ''
  type: Newsroom
  url: https://en.asilla.com/news
- group: auth
  href: https://artifacts.apis.io/asilla/security/asilla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asilla-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://en.asilla.com
- group: commercial
  href: https://artifacts.apis.io/asilla/terms/asilla-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asilla-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asilla/privacy/asilla-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asilla-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asilla/eligibility/asilla-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/asilla-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/asilla/ai-preferences/asilla-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/asilla-ai-preferences.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://equityzen.com/company/asilla
  reason: no-developer-program
  state: none
created: '2026-09-26'
description: We are a global company that independently develops world‑class behavior recognition AI. AJIRA’s “Behavior Recognition AI” builds a friendly environment for all people and realizes a safe and secure world.
image: https://cdn.prod.website-files.com/64142097dba367215db4d3ae/64a3ed88a8ac4682794a7a36_sns-ogp.jpg
layout: provider
modified: '2026-09-26'
name: Asilla
nav: Providers
network: true
overview: Asilla is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Behavior-Recognition, Security, and Video Analytics.
random_paper: 30
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 12.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.61
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 12.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asilla/asilla-2026-10-11T100536.png
security:
- kind: domain-security
  name: Asilla Domain Security
  slug: asilla-domain-security
  summary_line: TLSv1.3 · HSTS
slug: asilla
tags:
- Company
- Artificial Intelligence
- Behavior-Recognition
- Security
- Video Analytics
website: https://en.asilla.com
---
