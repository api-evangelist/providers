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
  score: 9.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The multi-tenant commerce backend Amboras operates at api.amboras.com. Every Amboras-built storefront calls it through the Medusa JS SDK, sending a publishable API key (x-publishable-api-key, pk_ pref
  name: Amboras Storefront Backend
  slug: amboras-storefront-backend
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/amboras/rate-limits/amboras-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amboras-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/amboras/security/amboras-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amboras-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amboras/security/amboras-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amboras-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.amboras.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.amboras.com/security
- group: auth
  href: https://artifacts.apis.io/amboras/security/amboras-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amboras-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amboras.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.amboras.com/what-is-amboras
- group: commercial
  title: ''
  type: Pricing
  url: https://www.amboras.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.amboras.com/register
- group: start
  title: ''
  type: Login
  url: https://admin.amboras.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amboras.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amboras.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://www.amboras.com/status
- group: operate
  title: ''
  type: Support
  url: https://www.amboras.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Amboras
- group: auth
  href: https://artifacts.apis.io/amboras/authentication/amboras-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amboras-authentication.yml
- group: design
  href: https://artifacts.apis.io/amboras/conventions/amboras-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amboras-conventions.yml
- group: design
  href: https://artifacts.apis.io/amboras/errors/amboras-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amboras-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amboras/lifecycle/amboras-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amboras-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amboras/conformance/amboras-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amboras-conformance.yml
- group: operate
  href: https://artifacts.apis.io/amboras/changelog/amboras-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amboras-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/amboras/plans/amboras-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amboras-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/amboras/packages/amboras-packages.yml
  title: ''
  type: Packages
  url: packages/amboras-packages.yml
- group: build
  href: https://artifacts.apis.io/amboras/packages/amboras-packages.yml
  title: ''
  type: SDKs
  url: packages/amboras-packages.yml
- group: design
  href: https://artifacts.apis.io/amboras/components/amboras-components.yml
  title: ''
  type: Components
  url: components/amboras-components.yml
- group: agent
  href: https://artifacts.apis.io/amboras/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/amboras/llms/amboras-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amboras-llms.txt
- group: commercial
  href: https://artifacts.apis.io/amboras/terms/amboras-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amboras-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amboras/privacy/amboras-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amboras-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amboras/compliance/amboras-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amboras-compliance.yml
- group: other
  href: https://artifacts.apis.io/amboras/eligibility/amboras-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amboras-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amboras/ai-preferences/amboras-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amboras-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amboras/data-license/amboras-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amboras-data-license.yml
created: '2026-07-17'
description: 'Amboras is an AI-native e-commerce platform - positioned as "the AI-native Shopify" - that puts an entire online store on autopilot. Merchants build or rebuild a storefront by talking to AI in natural language, and Amboras then autonomously generates design, copy, and product imagery, runs generative A/B tests, adjusts pricing and offers, and reads first-party analytics to continuously optimize conversion rate, retention, and average order value. It includes integrated checkout via Stripe and PayPal and first-party session, funnel, and revenue tracking with no third-party pixels. Founded in 2025 in San Francisco by Imad and Amin Mokadem, Amboras is a Y Combinator Spring 2026 (P26) company. Amboras publishes no developer portal, API reference, OpenAPI or GraphQL schema, but it does operate a real machine surface: a multi-tenant Medusa v2 backend at api.amboras.com that every storefront calls with a publishable key plus an X-Store-Environment-ID tenant header, a first-party npm
  scope of 33 TypeScript packages (@amboras-dev) implementing a 24-slot storefront plugin system, and a public GitHub organization of 458 provisioned Next.js storefront repositories that each ship Amboras-authored agent operating instructions.'
finops:
- has_sources: true
  method: derived
  name: Amboras Finops
  primary_unit: billed yearly
  service_category: ''
  slug: amboras-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amboras.png
layout: provider
modified: '2026-08-13'
name: Amboras
nav: Providers
network: true
overview: 'Amboras is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Artificial Intelligence, Generative AI, and Automation.


  Amboras'' developer surface includes documentation, pricing, signup flow, support, authentication, changelog, and 28 more developer resources.'
plans:
- name: Amboras Plans Pricing
  plan_count: 7
  slug: amboras-plans-pricing
- name: Amboras Price Estimates
  plan_count: 0
  slug: amboras-price-estimates
random_paper: 21
rate_limits:
- limit_count: 0
  name: Amboras Rate Limits
  slug: amboras-rate-limits
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 19.5
      score: 30.5
      weight: 0.15
    base: 41.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.77
  coverage:
    artifact_dirs: 28
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 42.8
  provenance:
    conformance: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amboras/amboras-2026-07-25T200029.png
security:
- kind: authentication
  name: Amboras Authentication
  slug: amboras-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Amboras Domain Security
  slug: amboras-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amboras Vulnerability Disclosure
  slug: amboras-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Amboras Trust Center
  slug: amboras-trust-center
  summary_line: SOC 2 Type II, ISO 27001, PCI DSS, HIPAA Ready, GDPR, CCPA
slug: amboras
tags:
- Company
- E-Commerce
- Artificial Intelligence
- Generative AI
- Automation
- Conversion Rate Optimization
- Retail
- No-Code Store Builder
- Y Combinator
- Agentic Commerce
- Storefront
- Payments
- Checkout
- Analytics
- Headless Commerce
- Medusa
- Plugins
- Multi-Tenant
website: https://www.amboras.com/
---
