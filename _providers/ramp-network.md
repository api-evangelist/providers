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
    oss_license_coverage: most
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
api_count: 2
apis:
- description: Public REST API used alongside the Ramp Instant widget. Exposes available on-ramp assets and prices, off-ramp assets and prices, supported fiat currencies, payment methods, payout methods, on-ramp pur
  name: Ramp Network Host API
  slug: ramp-network-host-api
- description: Client-side integration surface for Ramp Network. The Ramp Instant SDK renders the Ramp widget in overlay, embedded, hosted, mobile or auto variants and emits a typed event stream (WIDGET_CLOSE, WIDGE
  name: Ramp Instant SDK and Widget
  slug: ramp-network-instant-sdk
artifact_total: 10
asyncapis:
- description: ''
  name: Ramp Network Webhooks
  slug: ramp-network-webhooks
common:
- group: commercial
  title: MIT
  type: License
  url: https://github.com/RampNetwork/ramp-instant-sdk/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/ramp-network/security/ramp-network-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ramp-network-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://rampnetwork.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rampnetwork.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rampnetwork.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rampnetwork.com/rest-api-v3-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rampnetwork.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.rampnetwork.com/en/
- group: company
  title: ''
  type: Blog
  url: https://rampnetwork.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RampNetwork
- group: commercial
  title: ''
  type: Pricing
  url: https://rampnetwork.com/pricing-policy
- group: start
  title: ''
  type: SignUp
  url: https://rampnetwork.com/contact-sales
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rampnetwork.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rampnetwork.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/ramp-network/packages/ramp-network-packages.yml
  title: ''
  type: Packages
  url: packages/ramp-network-packages.yml
- group: build
  href: https://artifacts.apis.io/ramp-network/packages/ramp-network-packages.yml
  title: ''
  type: SDKs
  url: packages/ramp-network-packages.yml
- group: auth
  href: https://artifacts.apis.io/ramp-network/authentication/ramp-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ramp-network-authentication.yml
- group: design
  href: https://artifacts.apis.io/ramp-network/conventions/ramp-network-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ramp-network-conventions.yml
- group: design
  href: https://artifacts.apis.io/ramp-network/errors/ramp-network-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ramp-network-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ramp-network/lifecycle/ramp-network-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ramp-network-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ramp-network/conformance/ramp-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ramp-network-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ramp-network/conformance/ramp-network-conformance.yml
  title: ''
  type: Compliance
  url: conformance/ramp-network-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ramp-network/security/ramp-network-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ramp-network-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ramp-network/security/ramp-network-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ramp-network-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ramp-network/security/ramp-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ramp-network-domain-security.yml
- group: start
  href: https://artifacts.apis.io/ramp-network/sandbox/ramp-network-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ramp-network-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ramp-network/asyncapi/ramp-network-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ramp-network-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/ramp-network/rate-limits/ramp-network-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ramp-network-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ramp-network/plans/ramp-network-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ramp-network-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ramp-network/data-model/ramp-network-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ramp-network-data-model.yml
- group: design
  href: https://artifacts.apis.io/ramp-network/components/ramp-network-components.yml
  title: ''
  type: Components
  url: components/ramp-network-components.yml
- group: agent
  href: https://artifacts.apis.io/ramp-network/llms/ramp-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ramp-network-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ramp-network/terms/ramp-network-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ramp-network-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ramp-network/privacy/ramp-network-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ramp-network-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ramp-network/compliance/ramp-network-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ramp-network-compliance.yml
- group: other
  href: https://artifacts.apis.io/ramp-network/eligibility/ramp-network-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ramp-network-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ramp-network/ai-preferences/ramp-network-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ramp-network-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ramp-network/data-license/ramp-network-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ramp-network-data-license.yml
created: '2026-08-26'
description: Ramp Network (Ramp Swaps Ltd) is a London-headquartered fiat-to-crypto on-ramp and off-ramp provider that lets wallets, dApps, exchanges and consumer apps embed crypto purchase, sale and swap flows without becoming a regulated money-services business themselves. Integrators embed the Ramp Instant widget (overlay, embedded, hosted or auto variant) via the TypeScript/JavaScript SDK or the native Android, iOS, React Native and Flutter SDKs, and drive it from a public REST "Host API" at https://api.rampnetwork.com/api that exposes available on-ramp and off-ramp assets with live prices, supported fiat currencies, payment methods, payout methods, purchase and off-ramp sale quotations, and purchase/sale status lookup. Transaction lifecycle is delivered back to the integrator over ECDSA-signed webhooks and SDK events. Ramp Network is registered with the UK FCA as a cryptoasset firm, authorised as a Crypto Asset Service Provider by the Central Bank of Ireland, registered as an MSB with
  FinCEN, and holds SOC 2 Type 1 certification.
finops:
- has_sources: true
  method: derived
  name: Ramp Network Finops
  primary_unit: ''
  service_category: ''
  slug: ramp-network-finops
  template: true
image: https://cdn.prod.website-files.com/63fe1b7ead2cd2d5e0af02e7/6a71d2700c40d60ae5214375_faviconwhite.png
layout: provider
modified: '2026-08-26'
name: Ramp Network
nav: Providers
network: true
overview: 'Ramp Network is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Payments, Fintech, On-Ramp, and Off-Ramp.


  The Ramp Network catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Ramp Network''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Ramp Network Plans Pricing
  plan_count: 0
  slug: ramp-network-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Ramp Network Rate Limits
  slug: ramp-network-rate-limits
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.72
      facet: regulatory
      mean: 19.5
      score: 37.6
      weight: 0.15
    base: 48.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.77
  coverage:
    artifact_dirs: 32
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 60.5
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 50.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ramp-network/ramp-network-2026-09-02T152834.png
security:
- kind: authentication
  name: Ramp Network Authentication
  slug: ramp-network-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Ramp Network Domain Security
  slug: ramp-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ramp Network Vulnerability Disclosure
  slug: ramp-network-vulnerability-disclosure
  summary_line: Intigriti
- kind: trust-center
  name: Ramp Network Trust Center
  slug: ramp-network-trust-center
  summary_line: SOC 2 Type 1, GDPR, SOC 2 / ISO 27001
slug: ramp-network
tags:
- Cryptocurrency
- Payments
- Fintech
- On-Ramp
- Off-Ramp
- Blockchain
- Web3
- Wallets
- Digital Assets
- Compliance
- Embedded Finance
website: https://rampnetwork.com
---
