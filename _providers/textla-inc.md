---
access_model:
  confidence: high
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://textla.com
- group: other
  title: ''
  type: Product
  url: https://www.textla.com/product
- group: commercial
  title: ''
  type: Pricing
  url: https://www.textla.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.textla.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.textla.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.textla.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.textla.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.textla.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.textla.com/login
- group: auth
  href: https://artifacts.apis.io/textla-inc/security/textla-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/textla-inc-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.textla.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.textla.com/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.textla.com/en/collections/3372929-get-started-with-textla
- group: agent
  href: https://artifacts.apis.io/textla-inc/well-known/textla-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/textla-inc-well-known.yml
- group: auth
  href: https://artifacts.apis.io/textla-inc/authentication/textla-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/textla-inc-authentication.yml
- group: design
  href: https://artifacts.apis.io/textla-inc/conformance/textla-inc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/textla-inc-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/textla-inc/plans/textla-inc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/textla-inc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/textla-inc/rate-limits/textla-inc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/textla-inc-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/textla-inc/errors/textla-inc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/textla-inc-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/textla-inc/llms/textla-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/textla-inc-llms.txt
- group: commercial
  href: https://artifacts.apis.io/textla-inc/terms/textla-inc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/textla-inc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/textla-inc/privacy/textla-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/textla-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/textla-inc/eligibility/textla-inc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/textla-inc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/textla-inc/ai-preferences/textla-inc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/textla-inc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/textla-inc/data-license/textla-inc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/textla-inc-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Textla ships only an end-user web app — every spec path (/openapi.json, /swagger.json, /api-docs, /graphql, /llms.txt) 404s on www.textla.com and app.textla.com, its own api.textla.com DNS record answers Cloudflare 1016 "origin DNS error" with nothing behind it, and the one live GraphQL endpoint (portal-api.textla.com/graphql) is the undocumented internal backend for app.textla.com with introspection disabled.
  evidence:
  - status: 404
    url: https://www.textla.com/openapi.json
  - status: 530
    url: https://api.textla.com/openapi.json
  - status: 404
    url: https://app.textla.com/llms.txt
  - status: 400
    url: https://portal-api.textla.com/graphql
  - status: 200
    url: https://auth.textla.com/.well-known/openid-configuration
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Textla is a business texting platform for sending bulk SMS marketing campaigns and two-way conversational messages to customers. It provides contact list segmentation, message scheduling and personalization, a shared team inbox for direct/two-way replies, contact management with CSV import, and real-time delivery verification and analytics, backed by US-based human support via phone, email, and live chat. The company promotes low per-message rates and reports 2B+ messages sent for 21K+ businesses. Textla is a Zapier partner for no-code automation; as of this profile it does not publish a public developer API, SDKs, or developer documentation.
image: https://cdn.prod.website-files.com/6621259acbeea8020086d69d/66460f7a6c72efba3794bea2_Textla%20OG%20Image.png
layout: provider
modified: '2026-08-13'
name: Textla
nav: Providers
network: true
overview: 'Textla is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SMS, Text Messaging, Business Messaging, and Bulk SMS.


  Textla''s developer surface includes pricing, engineering blog, support, signup flow, documentation, getting-started guide, authentication, and 18 more developer resources.'
plans:
- name: Textla Plans Pricing
  plan_count: 3
  slug: textla-inc-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Textla Rate Limits
  slug: textla-inc-rate-limits
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 20.4
      score: 17.9
      weight: 0.15
    base: 30.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.57
  coverage:
    artifact_dirs: 18
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 30.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/textla-inc/textla-inc-2026-09-02T163313.png
security:
- kind: authentication
  name: Textla Authentication
  slug: textla-inc-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Textla Domain Security
  slug: textla-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: textla-inc
tags:
- Company
- SMS
- Text Messaging
- Business Messaging
- Bulk SMS
- Communications
- Marketing
- Customer Engagement
website: https://textla.com
---
