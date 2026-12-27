---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Server-side Enterprise REST API for managing reviews (list/get/update/reply), review groups, customers and profiles, loyalty (rules, transactions, VIP tiers, coupons), survey and quiz responses, trans
  name: Okendo Merchant REST API
  slug: okendo-merchant-rest-api
- description: Public, unauthenticated read API (scoped by okendo_user_id in the path) for displaying published reviews, review aggregates, review media, AI review summaries/keywords and product questions across pro
  name: Okendo Storefront REST API
  slug: okendo-storefront-rest-api
artifact_total: 9
asyncapis:
- description: ''
  name: Okendo Webhooks
  slug: okendo-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.okendo.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.okendo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.okendo.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.okendo.io/merchant-rest-api/endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.okendo.io/merchant-rest-api/quick-start
- group: operate
  title: ''
  type: Support
  url: https://support.okendo.io
- group: company
  title: ''
  type: Blog
  url: https://okendo.io/resources/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://okendo.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://okendo.io/legal-merchants/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://okendo.io/legal-end-users/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.okendo.io/
- group: auth
  title: ''
  type: Security
  url: https://okendo.io/security/
- group: auth
  href: https://artifacts.apis.io/okendo/security/okendo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/okendo-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.okendo.io/
- group: auth
  href: https://artifacts.apis.io/okendo/authentication/okendo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/okendo-authentication.yml
- group: design
  href: https://artifacts.apis.io/okendo/conventions/okendo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/okendo-conventions.yml
- group: design
  href: https://artifacts.apis.io/okendo/asyncapi/okendo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/okendo-webhooks.yml
- group: build
  href: https://artifacts.apis.io/okendo/packages/okendo-packages.yml
  title: ''
  type: Packages
  url: packages/okendo-packages.yml
- group: build
  href: https://artifacts.apis.io/okendo/packages/okendo-packages.yml
  title: ''
  type: SDKs
  url: packages/okendo-packages.yml
- group: design
  href: https://artifacts.apis.io/okendo/components/okendo-components.yml
  title: ''
  type: Components
  url: components/okendo-components.yml
- group: agent
  href: https://artifacts.apis.io/okendo/mcp/okendo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/okendo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/okendo/llms/okendo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/okendo-llms.txt
- group: design
  href: https://artifacts.apis.io/okendo/lifecycle/okendo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/okendo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/okendo/conformance/okendo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/okendo-conformance.yml
- group: design
  href: https://artifacts.apis.io/okendo/data-model/okendo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/okendo-data-model.yml
- group: auth
  href: https://artifacts.apis.io/okendo/security/okendo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/okendo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/okendo/security/okendo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/okendo-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/okendo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: MCP Documentation
  type: MCPDocumentation
  url: https://support.okendo.io/en/articles/12672009-connect-your-okendo-mcp-server-to-chatgpt-and-claude
- group: commercial
  href: https://artifacts.apis.io/okendo/terms/okendo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/okendo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/okendo/privacy/okendo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/okendo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/okendo/compliance/okendo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/okendo-compliance.yml
- group: other
  href: https://artifacts.apis.io/okendo/eligibility/okendo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/okendo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/okendo/ai-preferences/okendo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/okendo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/okendo/data-license/okendo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/okendo-data-license.yml
created: '2026-07-17'
description: 'Okendo is a customer-marketing platform for ecommerce brands, centered on the Shopify ecosystem, that unifies product reviews and ratings, loyalty programs, referrals, quizzes and surveys to drive conversion and repeat purchases. For developers Okendo exposes two REST surfaces: a server-side Merchant (Enterprise) REST API (https://api.okendo.io/enterprise, HTTP Basic auth plus a dated okendo-api-version header) for reviews moderation, loyalty, customers, surveys, quizzes, settings and webhook management; and a public Storefront REST API for reading published reviews, aggregates, media and Q&A. It also ships embeddable on-site widgets, a Storefront Javascript API, and first-party Vue and Shopify Hydrogen component packages, plus a webhook event stream across reviews, loyalty, surveys, quizzes and referrals.'
image: https://www.okendo.io/favicon.ico
layout: provider
modified: '2026-09-06'
name: Okendo
nav: Providers
network: true
overview: 'Okendo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Applications, Reviews, Ratings, and E-Commerce.


  The Okendo catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Okendo''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, authentication, and 28 more developer resources.'
random_paper: 0
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 15.1
      score: 31.5
      weight: 0.15
    base: 41.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.5
  coverage:
    artifact_dirs: 26
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 43.5
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/okendo/okendo-2026-08-07T190049.png
security:
- kind: authentication
  name: Okendo Authentication
  slug: okendo-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Okendo Domain Security
  slug: okendo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Okendo Vulnerability Disclosure
  slug: okendo-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Okendo Trust Center
  slug: okendo-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: Manage Okendo loyalty points
  slug: okendo-manage-loyalty-points
  url: https://artifacts.apis.io/okendo/skills/okendo-manage-loyalty-points.md
- name: Moderate and reply to Okendo reviews
  slug: okendo-moderate-and-reply-to-reviews
  url: https://artifacts.apis.io/okendo/skills/okendo-moderate-and-reply-to-reviews.md
slug: okendo
tags:
- Company
- Business Applications
- Reviews
- Ratings
- E-Commerce
- Loyalty
- Customer Marketing
- Shopify
- Webhook
- Loyalty & Incentives
website: https://www.okendo.io/
---
