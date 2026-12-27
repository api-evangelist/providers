---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Chrysai API provides AI‑powered database operations via the MCP protocol. Documentation is at the Getting Started page.
  name: Chrysai API
  slug: chrysai-api
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/chrysai-com/rate-limits/chrysai-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chrysai-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chrysai-com/plans/chrysai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chrysai-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/chrysai-com/llms/chrysai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chrysai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/chrysai-com/well-known/chrysai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chrysai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/chrysai-com/hosts/chrysai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chrysai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/chrysai-com/vendors/chrysai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chrysai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chrysai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chrysai.com/privacy
- group: auth
  href: https://artifacts.apis.io/chrysai-com/security/chrysai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chrysai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chrysai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.chrysai.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.chrysai.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.chrysai.com/docs/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://www.chrysai.com/register
- group: commercial
  href: https://artifacts.apis.io/chrysai-com/terms/chrysai-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chrysai-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chrysai-com/privacy/chrysai-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chrysai-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chrysai-com/eligibility/chrysai-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chrysai-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chrysai-com/ai-preferences/chrysai-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chrysai-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chrysai-com/data-license/chrysai-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chrysai-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.chrysai.com/api/mcp
  - status: 200
    url: https://chrysai.com/
  reason: partner-login
  state: gated
created: '2026-11-03'
description: Chrysai provides an AI‑powered platform that lets developers describe data models in natural language and automatically creates, manages, and queries databases via the MCP protocol. The service offers instant schema generation, CRUD operations, and a low‑code interface for building real data applications, positioning itself at the intersection of AI, databases, and low‑code development.
image: https://www.chrysai.com/og-image.png
layout: provider
modified: '2026-11-03'
name: Chrysai
nav: Providers
network: true
overview: 'Chrysai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Database, MCP, Low-Code, and Data.


  Chrysai''s developer surface includes documentation, pricing, getting-started guide, signup flow, and 15 more developer resources.'
plans:
- name: Chrysai Plans Pricing
  plan_count: 3
  slug: chrysai-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 6
  name: Chrysai Rate Limits
  slug: chrysai-com-rate-limits
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 29.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.5
  coverage:
    artifact_dirs: 15
    catalog_earned: 56.0
    catalog_earned_first_party: 24.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chrysai-com/chrysai-com-2026-12-08T200023.png
security:
- kind: domain-security
  name: Chrysai Domain Security
  slug: chrysai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chrysai-com
tags:
- Artificial Intelligence
- Database
- MCP
- Low-Code
- Data
website: https://chrysai.com/
---
