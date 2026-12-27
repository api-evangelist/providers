---
access_model:
  confidence: medium
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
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
    consent_identity: signal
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/remarkable-ai/security/remarkable-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/remarkable-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/remarkable-ai/security/remarkable-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/remarkable-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/remarkable-ai/security/remarkable-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remarkable-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.beremarkable.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.beremarkable.ai/blog
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://www.beremarkable.ai/security
- group: agent
  href: https://artifacts.apis.io/remarkable-ai/llms/remarkable-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remarkable-ai-llms.txt
- group: design
  href: https://artifacts.apis.io/remarkable-ai/lifecycle/remarkable-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/remarkable-ai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/remarkable-ai/lifecycle/remarkable-ai-lifecycle.yml
  title: ''
  type: StatusPage
  url: lifecycle/remarkable-ai-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/remarkable-ai/plans/remarkable-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/remarkable-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/remarkable-ai/rate-limits/remarkable-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/remarkable-ai-rate-limits.yml
- group: operate
  title: ''
  type: Support
  url: https://help.beremarkable.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.chatdesk.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.beremarkable.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beremarkable.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beremarkable.ai/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/remarkable-ai/terms/remarkable-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/remarkable-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/remarkable-ai/privacy/remarkable-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/remarkable-ai-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/remarkable-ai/data-license/remarkable-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/remarkable-ai-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: 'Remarkable AI (Chatdesk, Inc.) sells an AI-plus-human customer-engagement service, not a developer product: its 34 "one-click integrations" all consume OTHER vendors'' APIs inbound, and across seven hosts on two domains the only API surfaces that exist are internal app plumbing — api.chatdesk.com answers HTTP 403 "Missing Authentication Token" on every path including the root, and the Spring Boot springdoc endpoint at trends.chatdesk.com/v3/api-docs HTTP 302s to /logout — while the marketing site, the 59-entry help-center llms.txt and the integrations page contain zero occurrences of "API", "webhook", "API key" or "developer".'
  evidence:
  - status: 403
    url: https://api.chatdesk.com/
  - status: 302
    url: https://trends.chatdesk.com/v3/api-docs
  - status: 404
    url: https://www.beremarkable.ai/openapi.json
  - status: 404
    url: https://www.chatdesk.com/openapi.json
  - status: 404
    url: https://www.beremarkable.ai/.well-known/agent-card.json
  - status: 200
    url: https://help.beremarkable.ai/llms.txt
  - status: 200
    url: https://www.chatdesk.com/integrations
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Remarkable AI is an AI-powered customer engagement platform for consumer and ecommerce brands, delivering 1:1 personalized messaging across email, SMS, and social channels. Its products span Retain (personalized win-back campaigns for lapsed customers), Support (24/7 AI-plus-human customer service that converts tickets into sales), and Acquire (AI-driven social engagement on TikTok, YouTube, X, and Reddit). The platform is used by 1,000+ ecommerce brands including SAXX, Hyper Skin, Nomadica, Kindra, StoryWorth, and Hot Topic, with plans starting at $1,500/month. Remarkable AI is the trading name of Chatdesk, Inc., which rebranded in 2024; its own terms of service state "We (Chatdesk, Inc. DBA Remarkable AI)", and the legacy chatdesk.com brand still carries the live pricing page, the responsible-disclosure program, and the Teams/Trends/Shift product surfaces. Remarkable AI was surfaced as a portfolio company of Partech and added to the API Evangelist network. It integrates INBOUND
  with roughly 34 third-party platforms (Shopify, Gorgias, Zendesk, Klaviyo, Kustomer, Freshdesk, Salesforce, TikTok and others) by consuming their APIs, but publishes no outbound API of its own: no OpenAPI, GraphQL SDL, MCP server, agent card, SDK, CLI, webhook catalog or developer portal was found across seven hosts on two domains.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/remarkable-ai.png
layout: provider
modified: '2026-08-13'
name: Remarkable AI
nav: Providers
network: true
overview: 'Remarkable AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Applicative Saas, Customer Engagement, Personalization, and E-Commerce.


  Remarkable AI''s developer surface includes engineering blog, support, pricing, and 16 more developer resources.'
plans:
- name: Remarkable AI Plans Pricing
  plan_count: 6
  slug: remarkable-ai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Remarkable AI Rate Limits
  slug: remarkable-ai-rate-limits
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 24.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.97
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 25.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/remarkable-ai/remarkable-ai-2026-09-02T153329.png
security:
- kind: domain-security
  name: Remarkable AI Domain Security
  slug: remarkable-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Remarkable AI Vulnerability Disclosure
  slug: remarkable-ai-vulnerability-disclosure
  summary_line: Bugcrowd · contact published
slug: remarkable-ai
tags:
- Company
- Applicative Saas
- Customer Engagement
- Personalization
- E-Commerce
- Artificial Intelligence
- Customer Service
- Marketing
website: https://www.beremarkable.ai/
---
