---
access_model:
  confidence: medium
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    error_semantics: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.scnd.com/
- group: docs
  title: ''
  type: Documentation
  url: https://features.scnd.com/
- group: docs
  title: ''
  type: APIReference
  url: https://features.scnd.com/v2.0/superadmin/oauth
- group: company
  title: ''
  type: Blog
  url: https://www.scnd.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.scnd.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.scnd.com/booking-engine-marketplace-specialist
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scnd.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/scnd/llms/scnd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scnd-llms.txt
- group: agent
  href: https://artifacts.apis.io/scnd/well-known/scnd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scnd-well-known.yml
- group: auth
  href: https://artifacts.apis.io/scnd/authentication/scnd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scnd-authentication.yml
- group: auth
  href: https://artifacts.apis.io/scnd/scopes/scnd-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/scnd-scopes.yml
- group: auth
  href: https://artifacts.apis.io/scnd/security/scnd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scnd-domain-security.yml
- group: design
  href: https://artifacts.apis.io/scnd/conformance/scnd-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scnd-conformance.yml
- group: auth
  href: https://artifacts.apis.io/scnd/conformance/scnd-conformance.yml
  title: ''
  type: Compliance
  url: conformance/scnd-conformance.yml
- group: design
  href: https://artifacts.apis.io/scnd/conventions/scnd-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scnd-conventions.yml
- group: other
  href: https://artifacts.apis.io/scnd/privacy/scnd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scnd-privacy-policy.yml
created: '2026-07-17'
description: Second (scnd) is a France-based SaaS platform for launching and scaling online service marketplaces, partner-discovery networks, and service-procurement solutions. Evolved from the open-source Cocorico marketplace project, Second helps companies buy, sell, and manage services online with native calendaring (when services are available), geolocation and geofencing (where services are available), and vendor management (with whom services are available). The platform covers KYC/KYB, escrow, pay-in and payouts, split payments, dynamic pricing and yield management, AI-driven search and vendor matching, and a headless, composable, RESTful API-driven architecture. It powers marketplaces for customers such as Accor, Allianz, Intersport, Siemens Energy, and Suez across dozens of countries, and is SOC 2 Type 2, ISO 27001, and GDPR compliant. Backed by Partech and 42CAP (EUR 4M raise).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scnd.png
layout: provider
modified: '2026-07-21'
name: Second (scnd)
nav: Providers
network: true
overview: 'Second (scnd) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Services, Vendor Management, and Payments.


  Second (scnd)''s developer surface includes documentation, API reference, engineering blog, support, signup flow, authentication, and 10 more developer resources.'
random_paper: 24
scopes:
- name: Second (scnd) Scopes
  scope_count: 2
  slug: scnd-scopes
  summary_line: 2 scopes · clientCredentials/password/authorizationCode
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 19.5
      score: 29.5
      weight: 0.15
    base: 18.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.3
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 20.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scnd/scnd-2026-09-02T154540.png
security:
- kind: authentication
  name: Second (scnd) Authentication
  slug: scnd-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Second (scnd) Domain Security
  slug: scnd-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: scnd
tags:
- Company
- Marketplace
- Services
- Vendor Management
- Payments
- OAuth
- Software-as-a-Service
- Procurement
- Authentication
website: https://www.scnd.com/
---
