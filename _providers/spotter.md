---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/spotter/security/spotter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spotter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spotter.com/
- group: other
  title: Spotter Studio
  type: Product
  url: https://www.spotterstudio.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spotter.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spotter.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.spotterstudio.com/blog
- group: operate
  title: Spotter Studio Help Center
  type: Support
  url: https://help.spotterstudio.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.spotterstudio.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.spotterstudio.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spotter-dev
- group: agent
  href: https://artifacts.apis.io/spotter/llms/spotter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spotter-llms.txt
- group: commercial
  href: https://artifacts.apis.io/spotter/plans/spotter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spotter-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spotter/rate-limits/spotter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spotter-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spotter/terms/spotter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spotter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spotter/privacy/spotter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spotter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spotter/eligibility/spotter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spotter-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spotter/ai-preferences/spotter-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spotter-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spotter/data-license/spotter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spotter-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Spotter ships Spotter Studio only as an end-user web app — the app's own backends (bowser/birdo/kirby.api.spotterstudio.com, read out of the SPA bundle) answer HTTP 503 to every anonymous request and publish no contract, and there is no developer portal, API reference, SDK, webhook surface or /llms.txt on any Spotter host.
  evidence:
  - status: 503
    url: https://bowser.api.spotterstudio.com/openapi.json
  - status: 404
    url: https://data-api.api.spotterstudio.com/openapi.json
  - status: 404
    url: https://www.spotter.com/developers
  - status: 404
    url: https://www.spotterstudio.com/llms.txt
  - status: 404
    url: https://www.spotterstudio.com/.well-known/agent-card.json
  - status: 401
    url: https://www.spotterstudio.com/pricing
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Spotter is a creator-economy platform that invests in YouTube creators through capital, catalog licensing, and brand partnerships, and connects brands with top long-form YouTube creators for marketing and content opportunities. Its Spotter Studio product provides AI-assisted tooling that helps creators plan, ideate, and optimize their content and titles. The company reports more than $1 billion invested in creators and over 43 billion monthly views across a network that includes creators such as MrBeast, Critical Role, and Sam and Colby. Spotter is backed by SoftBank Vision Fund. Spotter publishes no public developer API: contract discovery on 2026-08-13 found no OpenAPI, GraphQL SDL, AsyncAPI, MCP server or A2A agent card on any Spotter host, and the Spotter Studio application backends return 503 to anonymous callers. Spotter Studio is a consumer of the YouTube Data and Analytics APIs via Google OAuth, not a provider of one.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spotter.png
layout: provider
modified: '2026-08-13'
name: Spotter
nav: Providers
network: true
overview: 'Spotter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Creator Economy, Media, and YouTube.


  Spotter''s developer surface includes engineering blog, support, signup flow, and 15 more developer resources.'
plans:
- name: Spotter Plans Pricing
  plan_count: 0
  slug: spotter-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Spotter Rate Limits
  slug: spotter-rate-limits
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.0
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spotter/spotter-2026-09-02T160556.png
security:
- kind: domain-security
  name: Spotter Domain Security
  slug: spotter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spotter
tags:
- Company
- Consumer
- Creator Economy
- Media
- YouTube
- Video
- Marketing
- Content
- Creators
- Artificial Intelligence
website: https://www.spotter.com/
---
