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
  - sandbox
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
api_count: 2
apis:
- description: Live, versioned HTTP event-ingest API behind the Black Crow AI JavaScript tag. POST /v1/events/{event_name} accepts a JSON body identified by siteName, pageId and visitorId and carries the visit, purc
  name: Black Crow AI Events API
  slug: black-crow-ai-events-api
- description: Client-side JavaScript API exposed by the Black Crow AI tag as window.blackcrow. Brands push a binding ({app_name 'audience', bind 'scores_update', callback}) to receive Black Crow's real-time visitor
  name: Black Crow AI Global API
  slug: black-crow-ai-global-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/black-crow-ai/security/black-crow-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/black-crow-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/black-crow-ai/security/black-crow-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/black-crow-ai-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.blackcrow.ai/legal/security-policy
- group: auth
  href: https://artifacts.apis.io/black-crow-ai/well-known/black-crow-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/black-crow-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/black-crow-ai/well-known/black-crow-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/black-crow-ai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/black-crow-ai/llms/black-crow-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/black-crow-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/black-crow-ai/packages/black-crow-ai-packages.yml
  title: ''
  type: Packages
  url: packages/black-crow-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/black-crow-ai/packages/black-crow-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/black-crow-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/black-crow-ai/authentication/black-crow-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/black-crow-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/black-crow-ai/conventions/black-crow-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/black-crow-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/black-crow-ai/errors/black-crow-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/black-crow-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/black-crow-ai/lifecycle/black-crow-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/black-crow-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/black-crow-ai/conformance/black-crow-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/black-crow-ai-conformance.yml
- group: start
  href: https://artifacts.apis.io/black-crow-ai/sandbox/black-crow-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/black-crow-ai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/black-crow-ai/components/black-crow-ai-components.yml
  title: ''
  type: Components
  url: components/black-crow-ai-components.yml
- group: operate
  href: https://artifacts.apis.io/black-crow-ai/rate-limits/black-crow-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/black-crow-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/black-crow-ai/plans/black-crow-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/black-crow-ai-plans-pricing.yml
- group: docs
  title: ''
  type: Documentation
  url: https://blackcrow.zendesk.com/hc/en-us
- group: start
  title: ''
  type: GettingStarted
  url: https://blackcrow.zendesk.com/hc/en-us/articles/46541281990043-Getting-Started-with-Black-Crow-Storefronts-Onboarding
- group: company
  title: ''
  type: Blog
  url: https://www.blackcrow.ai/resources
- group: operate
  title: ''
  type: Support
  url: https://blackcrow.zendesk.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://www.blackcrow.ai/demo
- group: start
  title: ''
  type: Login
  url: https://app.blackcrow.ai/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blackcrow.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blackcrow.ai/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/october8ai
- group: company
  title: ''
  type: Website
  url: https://www.blackcrow.ai/
- group: commercial
  href: https://artifacts.apis.io/black-crow-ai/terms/black-crow-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/black-crow-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/black-crow-ai/privacy/black-crow-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/black-crow-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/black-crow-ai/eligibility/black-crow-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/black-crow-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/black-crow-ai/ai-preferences/black-crow-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/black-crow-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/black-crow-ai/data-license/black-crow-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/black-crow-ai-data-license.yml
created: '2026-07-17'
description: Black Crow AI is an ecommerce AI company that turns paid advertising traffic into predictable revenue using AI-generated post-click Storefronts. Storefronts are shopping experiences built specifically for paid ad traffic, kept aligned with ad creative and audience intent, generated in minutes through a no-code workflow, and optimized through structured split-test experimentation and continuous learning. Black Crow also exposes a script-based "Global API" callback that surfaces its real-time visitor prediction scores (delivered in under 20 milliseconds) so brands can ingest scores into any target platform. Surfaced as a portfolio company of Bloomberg Beta and enriched into the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/black-crow-ai.png
layout: provider
modified: '2026-08-12'
name: Black Crow AI
nav: Providers
network: true
overview: 'Black Crow AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Artificial Intelligence, Machine Learning, and Marketing.


  Black Crow AI''s developer surface includes authentication, sandbox, documentation, getting-started guide, engineering blog, support, signup flow, and 25 more developer resources.'
plans:
- name: Black Crow AI Plans Pricing
  plan_count: 0
  slug: black-crow-ai-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Black Crow AI Rate Limits
  slug: black-crow-ai-rate-limits
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 30.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.64
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 32.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/black-crow-ai/black-crow-ai-2026-07-25T203228.png
security:
- kind: authentication
  name: Black Crow AI Authentication
  slug: black-crow-ai-authentication
  summary_line: none/session · 3 schemes
- kind: domain-security
  name: Black Crow AI Domain Security
  slug: black-crow-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Black Crow AI Vulnerability Disclosure
  slug: black-crow-ai-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: black-crow-ai
tags:
- Company
- E-Commerce
- Artificial Intelligence
- Machine Learning
- Marketing
- Advertising
- Personalization
- Conversion Optimization
- Analytics
- Event Ingest
- Tag Management
- Shopify
website: https://www.blackcrow.ai/
---
