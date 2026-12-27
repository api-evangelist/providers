---
access_model:
  confidence: high
  label: Self-service with free trial
  onboarding: unknown
  pricing: paid
  public: true
  source:
  - https://www.thebrief.ai/pricing/
  - https://docs.thebrief.ai/public-api
  trial: true
  try_now: true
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
    error_semantics: documented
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
  score: 25.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Brief's versioned REST API for creative automation — list and search designs, templates and brand templates, read a template's editable elements and size variants, submit exports with element chan
  name: The Brief Public REST API
  slug: the-brief-public-rest-api
- description: A single POST GraphQL endpoint exposing the same data core as the REST API with arbitrary field selection — 48 queries and 49 mutations across designs, templates, brand kits, projects, folders, export
  name: The Brief Public GraphQL API
  slug: the-brief-public-graphql-api
- description: 'TheBrief API as documented publicly: 51 operations. Contract generated from the documentation by API Evangelist (2026-10-29); not the provider''s own document.'
  name: TheBrief API
  slug: creatopy-com-api
artifact_total: 15
asyncapis:
- description: ''
  name: Thebrief Webhooks
  slug: thebrief-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/thebrief/security/thebrief-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/thebrief-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.thebrief.ai/security/
- group: auth
  href: https://artifacts.apis.io/thebrief/security/thebrief-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thebrief-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thebrief.ai
- group: company
  title: ''
  type: Blog
  url: https://www.thebrief.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thebrief.ai/pricing/
- group: commercial
  href: https://artifacts.apis.io/thebrief/plans/thebrief-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thebrief-plans-pricing.yml
- group: operate
  title: ''
  type: Support
  url: https://help.thebrief.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.thebrief.ai/learning-hub/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thebrief.ai/legal-information/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thebrief.ai/legal-information/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thebrief-ai
- group: start
  title: ''
  type: Login
  url: https://app.thebrief.ai/
- group: start
  title: ''
  type: SignUp
  url: https://app.thebrief.ai/auth/create-account
- group: agent
  href: https://artifacts.apis.io/thebrief/llms/thebrief-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thebrief-llms.txt
- group: agent
  href: https://artifacts.apis.io/thebrief/llms/thebrief-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thebrief-docs-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.thebrief.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.thebrief.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.thebrief.ai/public-api
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/thebrieftechnical/the-brief-api/collection/1lfct1g/graphql-api
- group: docs
  href: https://artifacts.apis.io/thebrief/graphql/thebrief-public.graphql
  title: ''
  type: GraphQL
  url: graphql/thebrief-public.graphql
- group: auth
  href: https://artifacts.apis.io/thebrief/authentication/thebrief-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thebrief-authentication.yml
- group: design
  href: https://artifacts.apis.io/thebrief/conventions/thebrief-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thebrief-conventions.yml
- group: design
  href: https://artifacts.apis.io/thebrief/errors/thebrief-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/thebrief-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/thebrief/rate-limits/thebrief-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thebrief-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/thebrief/asyncapi/thebrief-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/thebrief-webhooks.yml
- group: design
  href: https://artifacts.apis.io/thebrief/data-model/thebrief-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thebrief-data-model.yml
- group: design
  href: https://artifacts.apis.io/thebrief/lifecycle/thebrief-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/thebrief-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/thebrief/lifecycle/thebrief-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/thebrief-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/thebrief/conformance/thebrief-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thebrief-conformance.yml
- group: design
  href: https://artifacts.apis.io/thebrief/components/thebrief-components.yml
  title: ''
  type: Components
  url: components/thebrief-components.yml
- group: agent
  href: https://artifacts.apis.io/thebrief/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/thebrief/compliance/thebrief-compliance.yml
  title: ''
  type: Attestations
  url: compliance/thebrief-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/thebrief/terms/thebrief-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thebrief-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thebrief/privacy/thebrief-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thebrief-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thebrief/eligibility/thebrief-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thebrief-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/thebrief/ai-preferences/thebrief-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thebrief-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thebrief/data-license/thebrief-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thebrief-data-license.yml
created: '2026-07-17'
description: The Brief (formerly Creatopy) is an AI-powered advertising creation platform that helps brands and agencies discover, create, launch, and optimize ads at scale. Its Ad Studio, AI agents (Discover, Create, Optimize), and native ad server generate on-brand creatives, resize a single design into 50+ ad formats, publish directly to networks like Meta, Google Ads, CM360, DV360 and Veeva, and optimize campaign performance with data-backed recommendations. Founded in 2021 and based in Romania, The Brief is a portfolio company of Point Nine. It ships a documented Public API on two co-equal surfaces — a REST API at https://api.thebrief.ai/v1 and a single GraphQL endpoint at https://graphql.thebrief.ai/public whose 186-type schema is readable by anonymous introspection — covering designs and templates, brand kits, projects and folders, exports and creatives, ad serving and ad-tag reporting, team users and roles, credits, and team webhooks. Authentication is a JWT bearer token minted from
  a clientId/clientSecret pair; the same signed token powers the App Integration flow that embeds the Ad Studio editor inside a customer's own product. No OpenAPI is published.
finops:
- has_sources: true
  method: derived
  name: TheBrief Finops
  primary_unit: seat
  service_category: ''
  slug: thebrief-finops
  template: false
image: https://cdn.sanity.io/images/8wzdrx7x/production/d9d93597b665708876d106aed92e87d0addafc41-760x175.svg
layout: provider
modified: '2026-08-12'
name: TheBrief
nav: Providers
network: true
overview: 'TheBrief is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including The Brief Public GraphQL API, and 2 more. Tagged areas include Company, Advertising, Creative, Design, and Artificial Intelligence.


  The TheBrief catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  TheBrief''s developer surface includes engineering blog, pricing, support, getting-started guide, signup flow, documentation, API reference, and 31 more developer resources.'
plans:
- name: TheBrief Plans Pricing
  plan_count: 5
  slug: thebrief-plans-pricing
- name: TheBrief Price Estimates
  plan_count: 0
  slug: thebrief-price-estimates
random_paper: 1
rate_limits:
- limit_count: 2
  name: TheBrief Rate Limits
  slug: thebrief-rate-limits
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 55.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.27
  coverage:
    artifact_dirs: 29
    catalog_earned: 63.0
    catalog_earned_first_party: 20.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 4.5
    contract_quality: 51.0
    developer_ergonomics: 59.9
    discoverability: 78.6
    operational_transparency: 38.1
  previous_composite: 57.3
  provenance:
    conformance: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thebrief/thebrief-2026-08-17T082340.png
security:
- kind: authentication
  name: TheBrief Authentication
  slug: thebrief-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: TheBrief Domain Security
  slug: thebrief-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: TheBrief Trust Center
  slug: thebrief-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 4
skills:
- name: Embed The Brief editor in your own product
  slug: thebrief-embed-editor-session
  url: https://artifacts.apis.io/thebrief/skills/thebrief-embed-editor-session.md
- name: Generate ad variations from a The Brief template
  slug: thebrief-generate-ad-variations
  url: https://artifacts.apis.io/thebrief/skills/thebrief-generate-ad-variations.md
- name: Serve a design as an ad tag and read its delivery report
  slug: thebrief-serve-and-report-ad-tags
  url: https://artifacts.apis.io/thebrief/skills/thebrief-serve-and-report-ad-tags.md
- name: Subscribe to The Brief team webhooks
  slug: thebrief-subscribe-to-webhooks
  url: https://artifacts.apis.io/thebrief/skills/thebrief-subscribe-to-webhooks.md
slug: thebrief
tags:
- Company
- Advertising
- Creative
- Design
- Artificial Intelligence
- Marketing
- Ad Serving
- Software-as-a-Service
- GraphQL
- Creative Automation
- Digital Asset Management
- Webhook
- Platform
website: https://www.thebrief.ai
---
