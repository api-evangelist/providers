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
- group: company
  title: ''
  type: Website
  url: https://www.hoop.app/
- group: company
  title: ''
  type: Blog
  url: https://www.hoop.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hoop.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hoop.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hoop.app/privacy
- group: agent
  href: https://artifacts.apis.io/hoop/llms/hoop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hoop-llms.txt
- group: auth
  href: https://artifacts.apis.io/hoop/security/hoop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hoop-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hoop/terms/hoop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hoop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hoop/privacy/hoop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hoop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hoop/eligibility/hoop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hoop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hoop/ai-preferences/hoop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hoop-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hoop/data-license/hoop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hoop-data-license.yml
created: '2026-07-17'
description: 'Hoop is an AI retention agent for Shopify subscription brands, built by the founding team behind Trello and backed by Index Ventures. It plugs into a brand''s helpdesk (Gorgias, Zendesk, or Kustomer), intercepts every subscription-cancellation ticket, and runs a tailored save conversation in the brand''s voice: it asks why the subscriber wants to leave, then matches a retention offer (pause, plan swap, discount, or skip) to the stated reason and writes the accepted change back to the billing tool (Recharge or Skio) automatically. Hoop logs every cancellation reason, offer, and outcome so brands learn why subscribers churn, and lets teams A/B test save offers through plain-English policy changes rather than macros. It is an end-user SaaS application rather than an API provider — it consumes the Shopify, Gorgias, Zendesk, Recharge, and Skio APIs and exposes no public developer API, SDK, or documentation of its own.'
image: https://www.hoop.app/landing/v1/og.jpg
layout: provider
modified: '2026-07-19'
name: Hoop
nav: Providers
network: true
overview: 'Hoop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Applications, Customer Retention, E-Commerce, and Shopify.


  Hoop''s developer surface includes engineering blog, pricing, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.26
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hoop/hoop-2026-07-25T221415.png
security:
- kind: domain-security
  name: Hoop Domain Security
  slug: hoop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hoop
tags:
- Company
- Business Applications
- Customer Retention
- E-Commerce
- Shopify
- Subscription
- Customer Service
- AI Agents
website: https://www.hoop.app/
---
