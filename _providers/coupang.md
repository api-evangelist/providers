---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Coupang Open API is a RESTful seller (vendor) API for managing the full marketplace lifecycle including product catalog creation, order processing, return and cancellation handling, settlement que
  name: Coupang Open API
  slug: coupang-open-api
- description: Coupang API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: Coupang API
  slug: coupang-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/coupang/rules/coupang-rules.yml
  title: ''
  type: Spectral
  url: rules/coupang-rules.yml
- group: design
  href: https://artifacts.apis.io/coupang/vocabulary/coupang-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coupang-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/coupang/authentication/coupang-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coupang-authentication.yml
- group: design
  href: https://artifacts.apis.io/coupang/conformance/coupang-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coupang-conformance.yml
- group: auth
  title: ''
  type: Security
  url: https://www.coupang.com/np/policies/vdp
- group: other
  href: https://artifacts.apis.io/coupang/hosts/coupang-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coupang-hosts.yml
- group: build
  href: https://artifacts.apis.io/coupang/integrations/coupang-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coupang-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coupang/vendors/coupang-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coupang-vendors.yml
- group: build
  href: https://artifacts.apis.io/coupang/packages/coupang-packages.yml
  title: ''
  type: SDKs
  url: packages/coupang-packages.yml
- group: build
  href: https://artifacts.apis.io/coupang/packages/coupang-packages.yml
  title: ''
  type: Packages
  url: packages/coupang-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.coupang.com/ko/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.coupang.com/
- group: commercial
  href: https://artifacts.apis.io/coupang/plans/coupang-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coupang-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coupang/rate-limits/coupang-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coupang-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coupang/finops/coupang-finops.yml
  title: ''
  type: FinOps
  url: finops/coupang-finops.yml
- group: auth
  href: https://artifacts.apis.io/coupang/security/coupang-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coupang-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coupang/security/coupang-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coupang-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coupang
- group: company
  title: ''
  type: Website
  url: https://www.coupang.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.coupangcorp.com/
- group: start
  title: ''
  type: SellerPortal
  url: https://wing.coupang.com/
- group: company
  title: ''
  type: About
  url: https://www.aboutcoupang.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coupang.com/np/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coupang.com/np/policies/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coupang
coverage:
  checked: '2026-12-08'
  detail: Developer portal pages render via JavaScript and do not expose a machine‑readable OpenAPI spec.
  evidence:
  - status: 302
    url: https://developers.coupangcorp.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2024-01-01'
description: Coupang is a leading South Korean e‑commerce platform that provides fast delivery of a broad assortment of goods, from groceries and electronics to fashion and household items, through its website and mobile applications. The company also operates a seller‑focused Open API that enables marketplace vendors to manage product catalogs, orders, returns, cancellations, settlements and customer inquiries programmatically. Coupang’s services span multiple Asian markets and emphasize rapid logistics, a customer‑centric experience, and a robust developer ecosystem for integration partners.
finops:
- has_sources: false
  method: generated
  name: Coupang Finops
  primary_unit: request
  service_category: API
  slug: coupang-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coupang.png
layout: provider
modified: '2026-04-28'
name: Coupang
nav: Providers
network: true
overview: 'Coupang is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cancellation, E-Commerce, South Korea, Marketplace, and OpenAPI.


  The Coupang catalog on APIs.io includes 1 Spectral governance ruleset.


  Coupang''s developer surface includes authentication, getting-started guide, documentation, and 22 more developer resources.'
plans:
- name: Coupang Plans Pricing
  plan_count: 3
  slug: coupang-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Coupang Rate Limits
  slug: coupang-rate-limits
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Coupang API Rules
  rule_count: 27
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 2
  slug: coupang-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 15.1
      score: 31.5
      weight: 0.15
    base: 27.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.41
  coverage:
    artifact_dirs: 20
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 9.5
    developer_ergonomics: 48.8
    discoverability: 57.1
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 30.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coupang/coupang-2026-06-20T175107.png
security:
- kind: authentication
  name: Coupang Authentication
  slug: coupang-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Coupang Domain Security
  slug: coupang-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Coupang Vulnerability Disclosure
  slug: coupang-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: coupang
tags:
- Cancellation
- E-Commerce
- South Korea
- Marketplace
- OpenAPI
- Order
- Product
- Returns
- Sellers
- Settlement
- Vendors
website: https://www.coupang.com
---
