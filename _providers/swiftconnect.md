---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
api_count: 1
apis:
- description: The SwiftConnect Developer API provides programmatic access to access credentials, permissions, people, buildings, readers and devices across the connected access network, so provisioning workflows ca
  name: SwiftConnect Developer API
  slug: swiftconnect-api
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://swiftconnect.com/feed/
- group: auth
  href: https://artifacts.apis.io/swiftconnect/security/swiftconnect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swiftconnect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.swiftconnect.com/
- group: docs
  title: ''
  type: Documentation
  url: https://swiftconnect.readme.io/
- group: company
  title: ''
  type: Blog
  url: https://swiftconnect.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://swiftconnect.com/blog/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.swiftconnect.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://accounts-v2.swiftconnect.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.swiftconnect.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.swiftconnect.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://swiftconnect.statuspage.io/
- group: design
  href: https://artifacts.apis.io/swiftconnect/lifecycle/swiftconnect-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/swiftconnect-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/swiftconnect/authentication/swiftconnect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swiftconnect-authentication.yml
- group: design
  href: https://artifacts.apis.io/swiftconnect/conventions/swiftconnect-conventions.yml
  title: ''
  type: Conventions
  url: conventions/swiftconnect-conventions.yml
- group: design
  href: https://artifacts.apis.io/swiftconnect/errors/swiftconnect-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/swiftconnect-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/swiftconnect/rate-limits/swiftconnect-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swiftconnect-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/swiftconnect/plans/swiftconnect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swiftconnect-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/swiftconnect/packages/swiftconnect-packages.yml
  title: ''
  type: Packages
  url: packages/swiftconnect-packages.yml
- group: design
  href: https://artifacts.apis.io/swiftconnect/conformance/swiftconnect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swiftconnect-conformance.yml
- group: agent
  href: https://artifacts.apis.io/swiftconnect/llms/swiftconnect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swiftconnect-llms.txt
- group: commercial
  href: https://artifacts.apis.io/swiftconnect/terms/swiftconnect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/swiftconnect-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/swiftconnect/privacy/swiftconnect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/swiftconnect-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/swiftconnect/eligibility/swiftconnect-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/swiftconnect-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/swiftconnect/ai-preferences/swiftconnect-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/swiftconnect-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/swiftconnect/data-license/swiftconnect-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/swiftconnect-data-license.yml
coverage:
  checked: '2026-08-29'
  detail: SwiftConnect's API reference is a ReadMe hub at swiftconnect.readme.io that is site-wide password-protected — every path returns the same shell whose canonical link is /password and whose meta description reads "This page is password-protected" — so the contract is unreadable even though the API itself is live and answers on api.swiftconnect.io.
  evidence:
  - status: 200
    url: https://swiftconnect.readme.io/
  - status: 401
    url: https://api.swiftconnect.io/credentials
  - status: 404
    url: https://api.swiftconnect.io/openapi.json
  - status: 404
    url: https://www.swiftconnect.com/developer-api/
  reason: customer-only-docs
  state: gated
created: '2026-08-29'
description: SwiftConnect operates a "connected access network" that unifies digital identity, physical access credentials and building infrastructure into one platform, so an employee badge can live in Apple, Google or Samsung Wallet and open the doors an employer has authorized. Founded in 2020 and headquartered in Stamford, Connecticut, the company sits between access-control systems (LenelS2, Software House C-CURE 9000, Genetec), credential providers (HID, LEGIC, Wavelynx), identity providers and workplace platforms, and automates credential issuance, permission changes and revocation across all of them. It exposes that capability programmatically through the SwiftConnect Developer API at https://api.swiftconnect.io — a JSON REST API using bearer JWT authentication and a versioned `application/vnd.swiftconnect.v2+json` media type — plus a mobile "universal provisioning SDK" for adding credentials to a device wallet. The API reference is published on a password-protected ReadMe hub, so
  no machine-readable contract is public.
image: https://swiftconnect.com/wp-content/uploads/2025/04/swiftconnect-icon.svg
layout: provider
modified: '2026-10-06'
name: SwiftConnect
nav: Providers
network: true
overview: 'SwiftConnect is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Access Control, Physical Security, Identity, and Credentials.


  SwiftConnect''s developer surface includes documentation, engineering blog, support, authentication, and 21 more developer resources.'
plans:
- name: SwiftConnect Plans Pricing
  plan_count: 0
  slug: swiftconnect-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: SwiftConnect Rate Limits
  slug: swiftconnect-rate-limits
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    base: 23.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.79
  coverage:
    artifact_dirs: 22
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
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swiftconnect/swiftconnect-2026-09-02T161355.png
security:
- kind: authentication
  name: SwiftConnect Authentication
  slug: swiftconnect-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SwiftConnect Domain Security
  slug: swiftconnect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swiftconnect
tags:
- Company
- Access Control
- Physical Security
- Identity
- Credentials
- Mobile Wallet
- Workplace
- Commercial Real Estate
- Provisioning
- IoT
website: https://www.swiftconnect.com/
---
