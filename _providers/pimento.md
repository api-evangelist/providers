---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.pimento.design/blog/
- group: auth
  href: https://artifacts.apis.io/pimento/security/pimento-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pimento-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pimento.design/
- group: start
  title: ''
  type: SignUp
  url: https://www.pimento.design/signup
- group: start
  title: ''
  type: Login
  url: https://www.pimento.design/auth
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pimento.design/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pimento.design/terms
- group: operate
  title: ''
  type: Support
  url: https://help.pimento.design/en/
- group: agent
  href: https://artifacts.apis.io/pimento/llms/pimento-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pimento-llms.txt
- group: commercial
  href: https://artifacts.apis.io/pimento/plans/pimento-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pimento-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pimento/rate-limits/pimento-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pimento-rate-limits.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pimentodesign
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@pimento.design
coverage:
  checked: '2026-08-12'
  detail: Pimento's only API is the first-party backend behind its own web app — https://app.pimento.design/api/* answers 401 {"detail":"Unable to authenticate"} to anonymous callers and is guarded by the Auth0 tenant gopimento.eu.auth0.com with audience https://api.gopimento.co (a name that does not resolve in public DNS) — and Pimento publishes no developer portal, reference, spec, or SDK for it anywhere; docs.pimento.design and api.pimento.design do not exist, and every /openapi.json, /llms.txt and /.well-known/* path on www and app answers 200 with the identical single-page-app shell rather than a document.
  evidence:
  - status: 401
    url: https://app.pimento.design/api/users/me
  - status: 200
    url: https://www.pimento.design/openapi.json
  - status: 200
    url: https://www.pimento.design/sitemap.xml
  - status: 200
    url: https://gopimento.eu.auth0.com/.well-known/openid-configuration
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Pimento is an AI ad-creative platform that helps marketing and advertising teams generate, analyze, and benchmark advertising creatives at scale. Its published product surface spans creative generation (Create), performance analysis (Analyze), competitive benchmarking (Benchmark), reusable brand kits, a Meta Score for predicting ad performance, multiformat output, and Meta Advantage+ support. Pimento is a venture-backed company in Partech''s portfolio. It ships an end-user SaaS application at app.pimento.design backed by a private REST API and an Auth0 tenant, but that API is first-party only: it is undocumented, returns 401 to anonymous callers, and is not offered to developers. No developer portal, API reference, OpenAPI or other machine-readable specification, SDK, package, webhook catalog, CLI, changelog, status page, public pricing page, or MCP/A2A agent surface is published anywhere on a Pimento-controlled host.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pimento.png
layout: provider
modified: '2026-10-06'
name: Pimento
nav: Providers
network: true
overview: 'Pimento is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Advertising, Creative, and Marketing.


  Pimento''s developer surface includes engineering blog, signup flow, support, YouTube channel, and 9 more developer resources.'
plans:
- name: Pimento Plans Pricing
  plan_count: 0
  slug: pimento-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Pimento Rate Limits
  slug: pimento-rate-limits
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 17.9
      score: 6.2
      weight: 0.15
    base: 9.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.49
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 7.5
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pimento/pimento-2026-09-02T151254.png
security:
- kind: authentication
  name: Pimento Authentication
  slug: pimento-authentication
  summary_line: oauth2/openIdConnect · 0 schemes
- kind: domain-security
  name: Pimento Domain Security
  slug: pimento-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pimento
tags:
- Company
- Artificial Intelligence
- Advertising
- Creative
- Marketing
- Generative AI
- AdTech
website: https://www.pimento.design/
---
