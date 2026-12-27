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
  href: https://artifacts.apis.io/colubrismx/hosts/colubrismx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/colubrismx-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://endoquestrobotics.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://endoquestrobotics.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://endoquestrobotics.com/media
- group: auth
  href: https://artifacts.apis.io/colubrismx/security/colubrismx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/colubrismx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://endoquestrobotics.com
- group: commercial
  href: https://artifacts.apis.io/colubrismx/terms/colubrismx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/colubrismx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/colubrismx/eligibility/colubrismx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/colubrismx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/colubrismx/ai-preferences/colubrismx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/colubrismx-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/colubrismx/data-license/colubrismx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/colubrismx-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://endoquestrobotics.com/mcp
  - status: 200
    url: https://endoquestrobotics.com
  - status: 403
    url: https://equityzen.com/company/colubrismx
  reason: no-developer-program
  state: none
created: '2026-10-09'
description: Colubrismx is a stub entry originating from the API Evangelist secondary‑market harvest. The company currently lacks a publicly verified corporate website, and no official API documentation or developer portal has been identified. This placeholder record will be enriched as further information becomes available, including a proper description, branding image, and link‑property pointers when they can be verified.
layout: provider
modified: '2026-10-09'
name: Colubrismx
nav: Providers
network: true
overview: Colubrismx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 16
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.63
  coverage:
    artifact_dirs: 10
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 37.5
    operational_transparency: 0.0
  previous_composite: 8.6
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
screenshot: https://apis.io/screenshots/colubrismx/colubrismx-2026-11-03T124904.png
security:
- kind: domain-security
  name: Colubrismx Domain Security
  slug: colubrismx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: colubrismx
tags:
- Company
website: https://endoquestrobotics.com
---
