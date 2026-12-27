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
- description: A data-feed API that returns every field in the FEVO Sales Report — orders and order adjustments — so a customer can pull FEVO transaction data directly into their own data warehouse. Queries run by O
  name: FEVO Order API
  slug: order-api
- description: The client-side embed surface. A single script tag loads GMWidget from gofevo.com (or gofevo.uk for the UK), and GMWidget.open('offerSlug') opens the FEVO Social Checkout drawer over the partner's own
  name: FEVO Embedded Checkout (Distributed Commerce Button)
  slug: embedded-checkout
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/fevo/security/fevo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fevo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fevo.com
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/fevo_stock/
- group: docs
  title: ''
  type: Documentation
  url: https://intercom.help/fevoenterprise/en/
- group: operate
  title: ''
  type: Support
  url: https://www.fevo.com/ticket-help
- group: company
  title: ''
  type: Blog
  url: https://www.fevo.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.fevo.com/demo-request
- group: start
  title: ''
  type: Login
  url: https://www.gofevo.com/manage/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wf.fevo.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wf.fevo.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fevo-tech
- group: operate
  href: https://artifacts.apis.io/fevo/changelog/fevo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fevo-changelog.yml
- group: build
  href: https://artifacts.apis.io/fevo/packages/fevo-packages.yml
  title: ''
  type: Packages
  url: packages/fevo-packages.yml
- group: build
  href: https://artifacts.apis.io/fevo/packages/fevo-packages.yml
  title: ''
  type: SDKs
  url: packages/fevo-packages.yml
- group: design
  href: https://artifacts.apis.io/fevo/components/fevo-components.yml
  title: ''
  type: Components
  url: components/fevo-components.yml
- group: design
  href: https://artifacts.apis.io/fevo/conventions/fevo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fevo-conventions.yml
- group: design
  href: https://artifacts.apis.io/fevo/lifecycle/fevo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fevo-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/fevo/authentication/fevo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fevo-authentication.yml
- group: design
  href: https://artifacts.apis.io/fevo/errors/fevo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fevo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fevo/conformance/fevo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fevo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/fevo/security/fevo-trust-center.yml
  title: ''
  type: Compliance
  url: security/fevo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fevo/security/fevo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fevo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fevo/security/fevo-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fevo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fevo/security/fevo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fevo-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/fevo/plans/fevo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fevo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fevo/rate-limits/fevo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fevo-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/fevo/llms/fevo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fevo-llms.txt
- group: other
  href: https://artifacts.apis.io/fevo/compliance/fevo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fevo-compliance.yml
created: '2026-08-12'
description: 'FEVO is a New York social-commerce and group-ticketing platform, launched in 2016, that lets fans buy, split and share orders for live events together. Its Social Checkout drawer and Distributed Commerce Button embed into a client''s own site, sitting in front of existing ticketing and inventory systems, while the FEVO Enterprise console at gofevo.com handles offer creation, gating, discounting, payouts and reporting. The developer surface is deliberately narrow: a client-side JavaScript widget (GMWidget) any partner can embed, and an Order API data feed that pushes FEVO Sales Report fields into a customer data warehouse using a User ID and Access Key issued by a FEVO representative. FEVO reports 800+ brands in sports, music and entertainment and more than 24 million tickets sold.'
image: https://cdn.prod.website-files.com/63c2beaea55341844ce65d4e/682d14798ca7154c6364947c_FEVO%20Logomark.png
layout: provider
modified: '2026-08-12'
name: Fevo
nav: Providers
network: true
overview: 'Fevo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ticketing, Event, Group Sales, and Social Commerce.


  Fevo''s developer surface includes documentation, support, engineering blog, signup flow, changelog, authentication, and 22 more developer resources.'
plans:
- name: Fevo Plans Pricing
  plan_count: 0
  slug: fevo-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Fevo Rate Limits
  slug: fevo-rate-limits
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 19.5
      score: 36.6
      weight: 0.15
    base: 28.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.82
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 28.6
  previous_composite: 30.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 36.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fevo/fevo-2026-09-02T145508.png
security:
- kind: authentication
  name: Fevo Authentication
  slug: fevo-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Fevo Domain Security
  slug: fevo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fevo Vulnerability Disclosure
  slug: fevo-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Fevo Trust Center
  slug: fevo-trust-center
  summary_line: SOC 2
slug: fevo
tags:
- Company
- Ticketing
- Event
- Group Sales
- Social Commerce
- E-Commerce
- Checkout
- Sports
- Live Entertainment
- Embedded Commerce
website: https://www.fevo.com
---
