---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Code Summary API provides endpoints for managing documentation, knowledge extraction, and integration with code repositories.
  name: Code Summary API
  slug: code-summary-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/codesummary/plans/codesummary-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codesummary-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/codesummary/llms/codesummary-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codesummary-llms.txt
- group: agent
  href: https://artifacts.apis.io/codesummary/well-known/codesummary-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codesummary-well-known.yml
- group: other
  href: https://artifacts.apis.io/codesummary/hosts/codesummary-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codesummary-hosts.yml
- group: other
  href: https://artifacts.apis.io/codesummary/vendors/codesummary-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codesummary-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://dashboard.codesummary.io/auth/signin
- group: auth
  href: https://artifacts.apis.io/codesummary/security/codesummary-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codesummary-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codesummary.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://codesummary.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://codesummary.io/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codesummary.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codesummary.io/privacy/
- group: commercial
  href: https://artifacts.apis.io/codesummary/terms/codesummary-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codesummary-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codesummary/privacy/codesummary-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codesummary-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/codesummary/eligibility/codesummary-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/codesummary-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/codesummary/ai-preferences/codesummary-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/codesummary-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/codesummary/data-license/codesummary-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/codesummary-data-license.yml
coverage:
  checked: '2026-10-16'
  detail: OpenAPI endpoints return HTML pages instead of machine‑readable JSON/YAML, preventing contract discovery.
  evidence:
  - status: 200
    url: https://codesummary.io/openapi.json
  - status: 200
    url: https://codesummary.io/openapi.yaml
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-16'
description: Code Summary provides a platform that synthesizes source code repositories into structured, reviewed knowledge systems. It offers hosted documentation, AI‑agent context, and team workflow tools, enabling developers to generate, edit, and publish living documentation that stays in sync with code changes. Users can start a free trial, explore pricing plans, and integrate the service with their repositories for continuous knowledge updates.
layout: provider
modified: '2026-10-16'
name: Code Summary
nav: Providers
network: true
overview: 'Code Summary is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Documentation, Artificial Intelligence, Knowledge, and Platform.


  Code Summary''s developer surface includes pricing, engineering blog, and 15 more developer resources.'
plans:
- name: Code Summary Plans Pricing
  plan_count: 3
  slug: codesummary-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 18.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.27
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 17.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/codesummary/codesummary-2026-11-03T124729.png
security:
- kind: domain-security
  name: Code Summary Domain Security
  slug: codesummary-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: codesummary
tags:
- Company
- Documentation
- Artificial Intelligence
- Knowledge
- Platform
website: https://codesummary.io/
---
