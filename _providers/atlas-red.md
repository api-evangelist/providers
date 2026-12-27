---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API providing real‑estate data, listings, permits, and market analytics.
  name: RED Atlas API
  slug: red-atlas-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/atlas-red/plans/atlas-red-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atlas-red-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://atlas.red/notices/security
- group: agent
  href: https://artifacts.apis.io/atlas-red/llms/atlas-red-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atlas-red-llms.txt
- group: auth
  href: https://artifacts.apis.io/atlas-red/well-known/atlas-red-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/atlas-red-security.txt
- group: auth
  href: https://artifacts.apis.io/atlas-red/well-known/atlas-red-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/atlas-red-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/atlas-red/well-known/atlas-red-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/atlas-red-app-security.txt
- group: auth
  href: https://artifacts.apis.io/atlas-red/well-known/atlas-red-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/atlas-red-api-security.txt
- group: agent
  href: https://artifacts.apis.io/atlas-red/well-known/atlas-red-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atlas-red-well-known.yml
- group: other
  href: https://artifacts.apis.io/atlas-red/hosts/atlas-red-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atlas-red-hosts.yml
- group: auth
  href: https://artifacts.apis.io/atlas-red/security/atlas-red-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/atlas-red-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/atlas-red/security/atlas-red-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlas-red-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atlas.red/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://atlas.red/en
- group: docs
  title: ''
  type: Documentation
  url: https://api.atlas.red/en/docs?section=credit-costs
- group: docs
  title: ''
  type: APIReference
  url: https://api.atlas.red/en/docs?section=credit-costs
- group: start
  title: ''
  type: GettingStarted
  url: https://atlas.red/en/about
- group: operate
  title: ''
  type: Support
  url: https://atlas.red/en/contact
- group: company
  title: ''
  type: Blog
  url: https://atlas.red/en/pr/news
- group: commercial
  title: ''
  type: Pricing
  url: https://atlas.red/en/pr/pricing
- group: start
  title: ''
  type: SignUp
  url: https://atlas.red/en/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atlas.red/en/notices/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atlas.red/
- group: commercial
  href: https://artifacts.apis.io/atlas-red/terms/atlas-red-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atlas-red-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atlas-red/eligibility/atlas-red-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atlas-red-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atlas-red/ai-preferences/atlas-red-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atlas-red-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/atlas-red/data-license/atlas-red-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atlas-red-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: API documentation is publicly available but no OpenAPI, GraphQL, AsyncAPI, or other machine‑readable spec is published.
  evidence:
  - status: 200
    url: https://api.atlas.red/en/docs?section=credit-costs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: RED Atlas Inc is Puerto Rico’s most advanced real‑estate data platform, delivering property records, permits, live listings, and market analytics through an AI‑enhanced API. Users can query property details, valuation, and permitting information via natural‑language prompts or direct API calls, with integrations for Claude, ChatGPT, Gemini, and Grok. The service offers free credits, tiered subscription plans, and enterprise options, supporting developers, brokers, lenders, and government agencies.
image: https://atlas.red/landing/logos/atlas-api.svg
layout: provider
modified: '2026-11-01'
name: RED Atlas Inc
nav: Providers
network: true
overview: 'RED Atlas Inc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Puerto Rico, Data Platform, AI Integration, and Property Records.


  RED Atlas Inc''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 19 more developer resources.'
plans:
- name: RED Atlas Inc Plans Pricing
  plan_count: 5
  slug: atlas-red-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: RED Atlas Inc Rate Limits
  slug: atlas-red-rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 20.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.86
  coverage:
    artifact_dirs: 27
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.9
  provenance:
    conformance: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atlas-red/atlas-red-2026-12-08T193143.png
security:
- kind: authentication
  name: RED Atlas Inc Authentication
  slug: atlas-red-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: RED Atlas Inc Domain Security
  slug: atlas-red-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RED Atlas Inc Vulnerability Disclosure
  slug: atlas-red-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: atlas-red
tags:
- Real Estate
- Puerto Rico
- Data Platform
- AI Integration
- Property Records
website: https://atlas.red/
---
