---
access_model:
  confidence: high
  gated: private
  gated_source:
  - tag:No Public API
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/aiflow/security/aiflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiflow.solutions/
- group: company
  title: ''
  type: Website
  url: https://www.veratainsight.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.veratainsight.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.veratainsight.com/company/contact
- group: company
  title: ''
  type: Blog
  url: https://www.veratainsight.com/resources/insights
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.veratainsight.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.veratainsight.com/privacy
- group: agent
  href: https://artifacts.apis.io/aiflow/well-known/aiflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiflow-well-known.yml
- group: auth
  href: https://artifacts.apis.io/aiflow/authentication/aiflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aiflow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aiflow/scopes/aiflow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aiflow-scopes.yml
- group: design
  href: https://artifacts.apis.io/aiflow/conformance/aiflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aiflow-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/aiflow/plans/aiflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiflow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aiflow/rate-limits/aiflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aiflow-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/aiflow/llms/aiflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiflow-llms.txt
- group: commercial
  href: https://artifacts.apis.io/aiflow/terms/aiflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aiflow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aiflow/privacy/aiflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aiflow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aiflow/eligibility/aiflow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aiflow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aiflow/ai-preferences/aiflow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aiflow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aiflow/data-license/aiflow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aiflow-data-license.yml
coverage:
  checked: '2026-09-14'
  detail: aiFlow ships only an end-user web application — the word "API" does not appear anywhere on the aiflow.solutions or veratainsight.com sites, and the company's own security page states the platform is "self-contained by design" with "no integration credentials to manage", so data leaves it by Excel and CSV export rather than through any interface.
  evidence:
  - status: 200
    url: https://www.veratainsight.com/
  - status: 200
    url: https://www.veratainsight.com/pricing
  - status: 200
    url: https://www.veratainsight.com/security
  - status: 404
    url: https://aiflow.solutions/llms.txt
  - status: 404
    url: https://aiflow.solutions/.well-known/api-catalog
  - status: 200
    url: https://auth.aiflow.solutions/.well-known/openid-configuration
  reason: no-developer-program
  state: none
created: '2026-09-14'
description: aiFlow (AiFlow, Inc., Y Combinator W23) is a San Francisco company building AI-powered executive intelligence for private equity talent teams and executive search firms, founded in 2022 by Nick Manske and Josh Gardner. Its platform reads public sources — company sites, press, deal announcements and professional profiles — to generate data-driven evaluations of C-level and board candidates, revenue estimates with published comparable-company methodology, transaction and funding history, backchannel and reference discovery, and search management. In 2025 the founders relaunched the product as Verata, Inc. at veratainsight.com; the aiFlow brand site and the company's Auth0 identity tenant at auth.aiflow.solutions both remain live and the Verata application authenticates against them. aiFlow publishes no developer program, no API documentation and no machine-readable API contract — its security page states the platform is self-contained by design with no third-party ATS or CRM integrations
  — so the only machine-readable documents it serves are the OpenID Connect and OAuth 2.0 authorization-server discovery documents that gate its own application.
image: https://res.cloudinary.com/verdiq/image/upload/v1769805304/verata/verata_private_equity_firm_network_paths.png
layout: provider
modified: '2026-09-14'
name: aiFlow
nav: Providers
network: true
overview: 'aiFlow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Executive Search, Private Equity, Talent Intelligence, and People Data.


  aiFlow''s developer surface includes pricing, support, engineering blog, authentication, and 16 more developer resources.'
plans:
- name: aiFlow Plans Pricing
  plan_count: 3
  slug: aiflow-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: aiFlow Rate Limits
  slug: aiflow-rate-limits
scopes:
- name: aiFlow Scopes
  scope_count: 14
  slug: aiflow-scopes
  summary_line: 14 scopes
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 22.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.41
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 24.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aiflow/aiflow-2026-10-11T093254.png
security:
- kind: authentication
  name: aiFlow Authentication
  slug: aiflow-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: aiFlow Domain Security
  slug: aiflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aiflow
tags:
- Company
- Executive Search
- Private Equity
- Talent Intelligence
- People Data
- Company Data
- Market Intelligence
- Artificial Intelligence
- Y Combinator
website: https://aiflow.solutions/
---
