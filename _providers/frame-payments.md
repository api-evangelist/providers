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
  - security
  - sandbox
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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
  score: 28.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Frame REST API for payments, payouts, accounts, KYC/identity, disputes, subscriptions, invoices, and usage-based billing. Bearer secret-key auth over HTTPS; page-based pagination; HMAC-SHA256 sign
  name: Frame API
  slug: frame-api
artifact_total: 8
asyncapis:
- description: ''
  name: Frame Payments Webhooks
  slug: frame-payments-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/frame-payments/plans/frame-payments-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frame-payments-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://framepayments.com/blog
- group: company
  title: ''
  type: Website
  url: https://framepayments.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.framepayments.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.framepayments.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.framepayments.com/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.framepayments.com/getting-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://help.framepayments.com
- group: commercial
  title: ''
  type: Pricing
  url: https://framepayments.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.framepayments.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://framepayments.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://framepayments.com/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Frame-Payments
- group: agent
  href: https://artifacts.apis.io/frame-payments/llms/frame-payments-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frame-payments-llms.txt
- group: build
  href: https://artifacts.apis.io/frame-payments/packages/frame-payments-packages.yml
  title: ''
  type: Packages
  url: packages/frame-payments-packages.yml
- group: build
  href: https://artifacts.apis.io/frame-payments/packages/frame-payments-packages.yml
  title: ''
  type: SDKs
  url: packages/frame-payments-packages.yml
- group: build
  href: https://artifacts.apis.io/frame-payments/cli/frame-payments-cli.yml
  title: ''
  type: CLI
  url: cli/frame-payments-cli.yml
- group: design
  href: https://artifacts.apis.io/frame-payments/components/frame-payments-components.yml
  title: ''
  type: Components
  url: components/frame-payments-components.yml
- group: auth
  href: https://artifacts.apis.io/frame-payments/authentication/frame-payments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/frame-payments-authentication.yml
- group: design
  href: https://artifacts.apis.io/frame-payments/conventions/frame-payments-conventions.yml
  title: ''
  type: Conventions
  url: conventions/frame-payments-conventions.yml
- group: design
  href: https://artifacts.apis.io/frame-payments/conventions/frame-payments-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/frame-payments-conventions.yml
- group: start
  href: https://artifacts.apis.io/frame-payments/sandbox/frame-payments-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/frame-payments-sandbox.yml
- group: design
  href: https://artifacts.apis.io/frame-payments/asyncapi/frame-payments-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/frame-payments-webhooks.yml
- group: design
  href: https://artifacts.apis.io/frame-payments/errors/frame-payments-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/frame-payments-problem-types.yml
- group: build
  href: https://artifacts.apis.io/frame-payments/errors/frame-payments-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/frame-payments-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/frame-payments/lifecycle/frame-payments-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/frame-payments-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/frame-payments/conformance/frame-payments-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frame-payments-conformance.yml
- group: auth
  href: https://artifacts.apis.io/frame-payments/security/frame-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frame-payments-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/frame-payments/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/frame-payments/terms/frame-payments-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/frame-payments-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/frame-payments/eligibility/frame-payments-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/frame-payments-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/frame-payments/ai-preferences/frame-payments-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/frame-payments-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/frame-payments/data-license/frame-payments-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/frame-payments-data-license.yml
created: '2026-07-17'
description: Frame Payments is a payments and compliance platform ("operating system") for high-compliance and high-risk merchants across regulated verticals including travel, crypto, telemedicine, gaming, gambling, the creator economy, and AI businesses. The frameOS platform unifies payments, payouts, KYC/KYB, identity verification, fraud detection (Sonar), geocompliance, disputes, subscriptions, and usage-based billing behind one REST API at api.framepayments.com/v1. Frame ships backend SDKs (Node, PHP, Ruby), mobile SDKs (iOS, Android, React Native), the Frame.js browser SDK with embeddable elements, a sandbox-only CLI, and HMAC-signed webhooks. Backed by Techstars.
finops:
- has_sources: true
  method: derived
  name: Frame Payments Finops
  primary_unit: transaction
  service_category: ''
  slug: frame-payments-finops
  template: false
image: https://framerusercontent.com/images/ZuP5qavgwprrdI5GSuMK3zq6P0.jpg
layout: provider
modified: '2026-10-06'
name: Frame Payments
nav: Providers
network: true
overview: 'Frame Payments is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Financial Services, Fintech, and KYC.


  The Frame Payments catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Frame Payments'' developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 26 more developer resources.'
plans:
- name: Frame Payments Plans Pricing
  plan_count: 8
  slug: frame-payments-plans-pricing
- name: Frame Payments Price Estimates
  plan_count: 0
  slug: frame-payments-price-estimates
random_paper: 9
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 19.5
      score: 30.0
      weight: 0.15
    base: 53.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.32
  coverage:
    artifact_dirs: 27
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 86.0
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 55.3
  provenance:
    conformance: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frame-payments/frame-payments-2026-07-25T215103.png
security:
- kind: authentication
  name: Frame Payments Authentication
  slug: frame-payments-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Frame Payments Domain Security
  slug: frame-payments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: frame-cli
  slug: frame-payments-frame-cli
  url: https://artifacts.apis.io/frame-payments/skills/frame-payments-frame-cli.md
slug: frame-payments
tags:
- Company
- Payments
- Financial Services
- Fintech
- KYC
- Compliance
- Fraud Prevention
- Billing
- Payouts
- Identity Verification
website: https://framepayments.com/
---
