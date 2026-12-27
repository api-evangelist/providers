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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.juullabs.com/feed/
- group: auth
  href: https://artifacts.apis.io/juul/security/juul-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juul-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.juullabs.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JuulLabs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.juullabs.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.juullabs.com/legal/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.juullabs.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.juullabs.com/about/newsroom/
- group: agent
  href: https://artifacts.apis.io/juul/well-known/juul-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/juul-well-known.yml
- group: auth
  href: https://artifacts.apis.io/juul/authentication/juul-authentication.yml
  title: ''
  type: Authentication
  url: authentication/juul-authentication.yml
- group: auth
  href: https://artifacts.apis.io/juul/scopes/juul-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/juul-scopes.yml
- group: design
  href: https://artifacts.apis.io/juul/conformance/juul-conformance.yml
  title: ''
  type: Conformance
  url: conformance/juul-conformance.yml
- group: build
  href: https://artifacts.apis.io/juul/packages/juul-packages.yml
  title: ''
  type: Packages
  url: packages/juul-packages.yml
- group: agent
  href: https://artifacts.apis.io/juul/llms/juul-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/juul-llms.txt
- group: commercial
  href: https://artifacts.apis.io/juul/plans/juul-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/juul-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/juul/rate-limits/juul-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/juul-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/juul/terms/juul-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/juul-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/juul/privacy/juul-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/juul-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/juul/eligibility/juul-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/juul-eligibility.yml
coverage:
  checked: '2026-08-23'
  detail: 'JUUL Labs is a consumer nicotine-products manufacturer with no developer program: the corporate site www.juullabs.com returns a real 404 for /developers, /api and every /.well-known path, and the only machine-readable document on any JUUL host is a first-party OAuth 2.0 discovery doc at https://www.juul.com/.well-known/openid-configuration that has no public client registration.'
  evidence:
  - status: 404
    url: https://www.juullabs.com/developers
  - status: 404
    url: https://www.juullabs.com/api
  - status: 404
    url: https://www.juul.com/openapi.json
  - status: 200
    url: https://www.juul.com/.well-known/openid-configuration
  - status: 403
    url: https://www.juul.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-08-23'
description: 'JUUL Labs is the San Francisco-headquartered maker of the JUUL vaporizer, a closed-system electronic nicotine delivery system (ENDS) sold to adult smokers in the United States, the United Kingdom, Canada and a small number of other regulated markets. The company designs and manufactures the JUUL device and its JUULpod cartridges, operates the age-verified direct-to-consumer storefront at juul.com, and pursues FDA Premarket Tobacco Product Application (PMTA) authorization for its products. JUUL Labs is a consumer hardware and regulated tobacco-products company, not a software vendor: it publishes no public API, no developer portal, and no machine-readable API contract. Its engineering organization does maintain a real, actively-released open source presence under the JuulLabs GitHub organization — Kotlin Multiplatform libraries for Bluetooth Low Energy (Kable), CoAP (koap), canvas drawing (krayon), logging (khronicle) and general utilities (tuulbox), published to Maven Central
  under the com.juul.* group IDs — and it serves a real OAuth 2.0 / OpenID Connect discovery document from its consumer commerce host for its own first-party web and mobile sign-in.'
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: JUUL
nav: Providers
network: true
overview: 'JUUL is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Products, Nicotine, Vaping, and Hardware.


  JUUL''s developer surface includes support, engineering blog, authentication, and 16 more developer resources.'
plans:
- name: JUUL Plans Pricing
  plan_count: 0
  slug: juul-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: JUUL Rate Limits
  slug: juul-rate-limits
scopes:
- name: JUUL Scopes
  scope_count: 4
  slug: juul-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.7
      facet: regulatory
      mean: 13.2
      score: 24.5
      weight: 0.15
    base: 16.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.58
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/juul/juul-2026-09-02T150010.png
security:
- kind: authentication
  name: JUUL Authentication
  slug: juul-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: JUUL Domain Security
  slug: juul-domain-security
  summary_line: TLSv1.3 · DMARC
slug: juul
tags:
- Company
- Consumer Products
- Nicotine
- Vaping
- Hardware
- Consumer Electronics
- Bluetooth Low Energy
- Open Source
- Kotlin Multiplatform
- Regulated Industry
website: https://www.juullabs.com/
---
