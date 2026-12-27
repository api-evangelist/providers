---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
  score: 24.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Prizeout partner integration surface. A partner loads the first-party JavaScript publisher SDK (prizeout-publisher-sdk.js), or the native iOS/Android SDK, and passes partner credentials plus a use
  name: Prizeout Publisher Widget and SDKs
  slug: prizeout-publisher-widget
artifact_total: 8
asyncapis:
- description: ''
  name: Prizeout Partner Callbacks
  slug: prizeout-partner-callbacks
common:
- group: company
  title: ''
  type: Website
  url: https://www.prizeout.com/
- group: company
  title: ''
  type: About
  url: https://www.prizeout.com/about/
- group: company
  title: ''
  type: Blog
  url: https://www.prizeout.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.prizeout.com/hc/en-us
- group: operate
  title: ''
  type: Contact
  url: https://www.prizeout.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prizeout.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prizeout.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prizeout
- group: start
  title: ''
  type: SignUp
  url: https://partners.prizeout.com/
- group: auth
  href: https://artifacts.apis.io/prizeout/security/prizeout-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/prizeout-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/prizeout/llms/prizeout-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prizeout-llms.txt
- group: build
  href: https://artifacts.apis.io/prizeout/packages/prizeout-packages.yml
  title: ''
  type: Packages
  url: packages/prizeout-packages.yml
- group: build
  href: https://artifacts.apis.io/prizeout/packages/prizeout-packages.yml
  title: ''
  type: SDKs
  url: packages/prizeout-packages.yml
- group: design
  href: https://artifacts.apis.io/prizeout/conformance/prizeout-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prizeout-conformance.yml
- group: design
  href: https://artifacts.apis.io/prizeout/errors/prizeout-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prizeout-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prizeout/lifecycle/prizeout-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prizeout-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/prizeout/authentication/prizeout-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prizeout-authentication.yml
- group: auth
  href: https://artifacts.apis.io/prizeout/security/prizeout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prizeout-domain-security.yml
- group: start
  href: https://artifacts.apis.io/prizeout/sandbox/prizeout-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/prizeout-sandbox.yml
- group: design
  href: https://artifacts.apis.io/prizeout/conventions/prizeout-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prizeout-conventions.yml
- group: design
  href: https://artifacts.apis.io/prizeout/components/prizeout-components.yml
  title: ''
  type: Components
  url: components/prizeout-components.yml
- group: operate
  href: https://artifacts.apis.io/prizeout/changelog/prizeout-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/prizeout-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/prizeout/plans/prizeout-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prizeout-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/prizeout/rate-limits/prizeout-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prizeout-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/prizeout/asyncapi/prizeout-partner-callbacks.yml
  title: ''
  type: Webhooks
  url: asyncapi/prizeout-partner-callbacks.yml
- group: commercial
  href: https://artifacts.apis.io/prizeout/terms/prizeout-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prizeout-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prizeout/privacy/prizeout-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prizeout-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prizeout/eligibility/prizeout-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prizeout-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prizeout/ai-preferences/prizeout-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prizeout-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/prizeout/data-license/prizeout-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prizeout-data-license.yml
created: '2026-08-26'
description: Prizeout is a New York City based advertising-technology and fintech company that turns a cash-out, payout or rewards balance into a bonused digital gift card. Its button sits on partner platforms wherever a withdrawal happens - online gaming and lottery apps, sportsbooks, earned-wage-access and payroll providers, insurance and marketplace platforms, and banks and credit unions - and runs a real-time auction in which participating brands bid to place a gift-card offer in front of the user, typically returning more value than the cash amount. Prizeout distributes the platform through an embeddable browser widget loaded by a first-party JavaScript publisher SDK, plus native iOS (Swift) and Android SDKs, and a set of partner-implemented HTTP callbacks for balance check, session validation and cash-out success/failure. Its CashBack+ product line (Offers, Actions, Pay and Credit Card Rewards) is delivered to credit unions through the Prizeout Partners CUSO.
image: https://assets.prizeout.com/widget/cobranded-logos/PrizeoutLogoCircle.svg
layout: provider
modified: '2026-08-26'
name: Prizeout
nav: Providers
network: true
overview: 'Prizeout is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Rewards, Gift Cards, and Payouts.


  The Prizeout catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Prizeout''s developer surface includes engineering blog, support, signup flow, authentication, sandbox, changelog, and 24 more developer resources.'
plans:
- name: Prizeout Plans Pricing
  plan_count: 0
  slug: prizeout-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Prizeout Rate Limits
  slug: prizeout-rate-limits
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 20.4
      score: 19.8
      weight: 0.15
    base: 38.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.55
  coverage:
    artifact_dirs: 26
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 38.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prizeout/prizeout-2026-09-02T152054.png
security:
- kind: authentication
  name: Prizeout Authentication
  slug: prizeout-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Prizeout Domain Security
  slug: prizeout-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Prizeout Vulnerability Disclosure
  slug: prizeout-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Prizeout Trust Center
  slug: prizeout-trust-center
  summary_line: trust center published
slug: prizeout
tags:
- Company
- Advertising
- Rewards
- Gift Cards
- Payouts
- Financial Services
- Credit Union
- Banking
- Loyalty
- Embedded Finance
- AdTech
- Fintech
website: https://www.prizeout.com/
---
