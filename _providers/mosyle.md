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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the Mosyle Business Apple device management platform. Requests are POSTed to operation endpoints under https://businessapi.mosyle.com/v1 (e.g. listdevices, listusers) with a JSON body and
  name: Mosyle Business API
  slug: mosyle-business-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/mosyle/security/mosyle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mosyle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mosyle.com/
- group: start
  title: ''
  type: Portal
  url: https://business.mosyle.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://business.mosyle.com/#pricing
- group: company
  title: ''
  type: Blog
  url: https://business.mosyle.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://mybusiness.mosyle.com/signup/
- group: start
  title: ''
  type: Login
  url: https://mybusiness.mosyle.com/
- group: operate
  title: ''
  type: Support
  url: https://business.mosyle.com/#support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mosyle.com/
- group: auth
  title: ''
  type: Compliance
  url: https://business.mosyle.com/security
- group: auth
  href: https://artifacts.apis.io/mosyle/authentication/mosyle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mosyle-authentication.yml
- group: design
  href: https://artifacts.apis.io/mosyle/conventions/mosyle-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mosyle-conventions.yml
- group: design
  href: https://artifacts.apis.io/mosyle/lifecycle/mosyle-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mosyle-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mosyle/errors/mosyle-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mosyle-error-codes.yml
- group: design
  href: https://artifacts.apis.io/mosyle/conformance/mosyle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mosyle-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mosyle/security/mosyle-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mosyle-trust-center.yml
- group: build
  href: https://artifacts.apis.io/mosyle/packages/mosyle-packages.yml
  title: ''
  type: Packages
  url: packages/mosyle-packages.yml
- group: other
  href: https://artifacts.apis.io/mosyle/compliance/mosyle-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mosyle-compliance.yml
created: '2026-07-17'
description: Mosyle is an Apple-focused unified endpoint management and endpoint security company that helps organizations deploy, manage, and protect Mac, iPhone, iPad, Apple TV, Apple Watch, and Vision Pro devices at work. Its cloud-native platform combines enterprise-grade Apple MDM, next-generation endpoint security (automated hardening & compliance, purpose-built Mac antivirus, AI-based automated Zero Trust, and Admin On-Demand privilege management), Apple-specific encrypted-DNS online privacy & security, macOS identity management & SSO (Mosyle Auth 2), and best-in-market apps & patch management. The Mosyle Business REST API (businessapi.mosyle.com/v1) lets IT teams programmatically query and act on managed devices and users using an accessToken (JWT) credential. Mosyle serves 65,000+ organizations worldwide.
image: https://business.mosyle.com/images/logos/mosyle_logo.png
layout: provider
modified: '2026-07-20'
name: Mosyle
nav: Providers
network: true
overview: 'Mosyle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Apple, Device Management, MDM, and Endpoint Security.


  Mosyle''s developer surface includes developer portal, pricing, engineering blog, signup flow, support, authentication, and 12 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 20.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.3
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 21.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mosyle/mosyle-2026-08-07T184321.png
security:
- kind: authentication
  name: Mosyle Authentication
  slug: mosyle-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Mosyle Domain Security
  slug: mosyle-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: trust-center
  name: Mosyle Trust Center
  slug: mosyle-trust-center
  summary_line: SOC 2 Type II
slug: mosyle
tags:
- Company
- Apple
- Device Management
- MDM
- Endpoint Security
- Identity
- SSO
- macOS
- iOS
- IT Operations
- Security
website: https://mosyle.com/
---
