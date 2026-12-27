---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/evertune/vendors/evertune-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evertune-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.evertune.ai/en/articles/17340782-evertune-onboarding-guide-starter-plan
- group: operate
  href: https://artifacts.apis.io/evertune/rate-limits/evertune-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/evertune-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.evertune.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.evertune.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.evertune.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.evertune.ai/
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.evertune.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.evertune.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.evertune.ai/resources/blog
- group: start
  title: ''
  type: Login
  url: https://auth.evertune.ai/u/login/identifier
- group: start
  title: ''
  type: SignUp
  url: https://www.evertune.ai/get-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evertune.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evertune.ai/legal/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/evertune-ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@evertune-ai/videos
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Evertune-AI
- group: agent
  href: https://artifacts.apis.io/evertune/llms/evertune-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evertune-llms.txt
- group: auth
  href: https://artifacts.apis.io/evertune/security/evertune-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evertune-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/evertune/well-known/evertune-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evertune-well-known.yml
- group: auth
  href: https://artifacts.apis.io/evertune/authentication/evertune-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evertune-authentication.yml
- group: auth
  href: https://artifacts.apis.io/evertune/scopes/evertune-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/evertune-scopes.yml
- group: design
  href: https://artifacts.apis.io/evertune/conformance/evertune-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evertune-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/evertune/plans/evertune-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evertune-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/evertune/terms/evertune-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evertune-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evertune/privacy/evertune-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evertune-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evertune/eligibility/evertune-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evertune-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/evertune/ai-preferences/evertune-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/evertune-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/evertune/data-license/evertune-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evertune-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: 'Evertune is a consumer of the model providers'' APIs rather than a publisher of one — its own FAQ says base-model data is "reachable only through direct API integration with the model provider" — and it ships no developer surface of its own: the pricing page''s two demo-led tiers name no API access, the Intercom help center holds three end-user articles, and app.evertune.ai is a closed SPA whose backend is undocumented; the only machine-readable thing Evertune serves is the Auth0 OIDC discovery document on auth.evertune.ai, which signs users in to that app.'
  evidence:
  - status: 200
    url: https://auth.evertune.ai/.well-known/openid-configuration
  - status: 200
    url: https://www.evertune.ai/pricing
  - status: 200
    url: https://docs.evertune.ai/llms.txt
  - status: 404
    url: https://www.evertune.ai/openapi.json
  - status: 404
    url: https://www.evertune.ai/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Evertune is a Generative Engine Optimization (GEO) and AI brand-intelligence platform that helps brands, marketers, and agencies understand, measure, and influence how they appear in AI-driven recommendations. As discovery shifts from traditional search engines to conversational answer engines like ChatGPT, Claude, Gemini, and Perplexity, Evertune tracks brand visibility and sentiment across 10+ AI models, analyzes how large language models describe a brand versus its competitors, and delivers prescriptive message and content briefs to improve that positioning. The platform combines large-scale prompt testing (100,000+ prompt responses per report via direct base-model API access), the EverPanel consumer panel, daily consumer-app data, an AI Brand Index and AI Brand Score, content activation, and AI advertising. Founded in 2024 by operators who helped scale The Trade Desk, Evertune is backed by Felicis and serves customers including Roku, WPP, athenahealth, and HexClad. Evertune
  is a data consumer of the major model APIs; it does not currently publish a first-party developer API, SDK, or OpenAPI.
image: https://cdn.prod.website-files.com/65fc8aa2e86478511b710078/68b8a3ea1e6fb2d5d5503742_Logo.svg
layout: provider
modified: '2026-08-13'
name: Evertune
nav: Providers
network: true
overview: 'Evertune is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Generative Engine Optimization, AI Search, Brand Monitoring, and Marketing Intelligence.


  Evertune''s developer surface includes getting-started guide, documentation, API reference, pricing, engineering blog, signup flow, YouTube channel, and 22 more developer resources.'
plans:
- name: Evertune Plans Pricing
  plan_count: 3
  slug: evertune-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Evertune Rate Limits
  slug: evertune-rate-limits
scopes:
- name: Evertune Scopes
  scope_count: 14
  slug: evertune-scopes
  summary_line: 14 scopes · authorizationCode/clientCredentials/implicit
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    base: 34.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.9
  coverage:
    artifact_dirs: 22
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 36.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evertune/evertune-2026-07-25T213740.png
security:
- kind: authentication
  name: Evertune Authentication
  slug: evertune-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Evertune Domain Security
  slug: evertune-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: evertune
tags:
- Company
- Generative Engine Optimization
- AI Search
- Brand Monitoring
- Marketing Intelligence
- AI Visibility
- Analytics
- Artificial Intelligence
website: https://www.evertune.ai/
---
