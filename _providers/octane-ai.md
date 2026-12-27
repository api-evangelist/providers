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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 7
asyncapis:
- description: ''
  name: Octane Ai Webhooks
  slug: octane-ai-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://octaneai.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.octaneai.com/en/collections/9496268-developer-docs
- group: docs
  title: ''
  type: Documentation
  url: https://help.octaneai.com
- group: start
  title: ''
  type: GettingStarted
  url: https://help.octaneai.com/en/articles/4346619-getting-started-with-quizzes
- group: operate
  title: ''
  type: Support
  url: https://help.octaneai.com
- group: company
  title: ''
  type: Blog
  url: https://octaneai.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://octaneai.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.octaneai.com/dashboard/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.octaneai.com/dashboard/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://octaneai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://octaneai.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/octaneai
- group: auth
  href: https://artifacts.apis.io/octane-ai/authentication/octane-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/octane-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/octane-ai/conventions/octane-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/octane-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/octane-ai/components/octane-ai-components.yml
  title: ''
  type: Components
  url: components/octane-ai-components.yml
- group: agent
  href: https://artifacts.apis.io/octane-ai/llms/octane-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/octane-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/octane-ai/security/octane-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/octane-ai-domain-security.yml
- group: design
  href: https://artifacts.apis.io/octane-ai/asyncapi/octane-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/octane-ai-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/octane-ai/plans/octane-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/octane-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/octane-ai/rate-limits/octane-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/octane-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/octane-ai/lifecycle/octane-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/octane-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/octane-ai/conformance/octane-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/octane-ai-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/octane-ai/terms/octane-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/octane-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/octane-ai/privacy/octane-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/octane-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/octane-ai/eligibility/octane-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/octane-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/octane-ai/ai-preferences/octane-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/octane-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/octane-ai/data-license/octane-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/octane-ai-data-license.yml
created: '2026-07-17'
description: 'Octane AI is an AI-powered quiz and product-recommendation platform for Shopify merchants, turning storefront browsers into buyers with no-code personalized quizzes, zero-party data capture, and its CORE-1 recommendation engine. It integrates with 50+ marketing, CRM, and automation tools (Klaviyo, Attentive, Postscript, Recharge, Gorgias, Zapier, Alloy) and syncs shopper data in real time. Its developer surface is client-side rather than a public REST API: an embeddable quiz widget that dispatches a documented set of browser JavaScript events (octane.quiz.*), custom CSS/JS injection hooks, a headless-store integration path, and a per-account API key plus webhook secret used for integrations and outbound webhook verification. Backed by Bullpen Capital and General Catalyst.'
finops:
- has_sources: true
  method: derived
  name: Octane AI Finops
  primary_unit: subscription
  service_category: ''
  slug: octane-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/octane-ai.png
layout: provider
modified: '2026-08-13'
name: Octane AI
nav: Providers
network: true
overview: 'Octane AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shopify, E-Commerce, Product Recommendations, and Quizzes.


  The Octane AI catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Octane AI''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, authentication, and 20 more developer resources.'
plans:
- name: Octane AI Plans Pricing
  plan_count: 3
  slug: octane-ai-plans-pricing
- name: Octane AI Price Estimates
  plan_count: 0
  slug: octane-ai-price-estimates
random_paper: 1
rate_limits:
- limit_count: 0
  name: Octane AI Rate Limits
  slug: octane-ai-rate-limits
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 46.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.11
  coverage:
    artifact_dirs: 26
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 48.8
    discoverability: 55.4
    operational_transparency: 21.4
  previous_composite: 47.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa-cpra
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/octane-ai/octane-ai-2026-08-07T185929.png
security:
- kind: authentication
  name: Octane AI Authentication
  slug: octane-ai-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Octane AI Domain Security
  slug: octane-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: octane-ai
tags:
- Company
- Shopify
- E-Commerce
- Product Recommendations
- Quizzes
- Personalization
- Zero-Party Data
- Marketing
- Conversion Optimization
- Artificial Intelligence
website: https://octaneai.com
---
