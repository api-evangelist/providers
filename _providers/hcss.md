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
  band: agent-ready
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: HCSS provides construction software APIs for its platform. Documentation requires authentication.
  name: HCSS API
  slug: hcss-api-2
- baseURL: https://api.hcssapps.com/precon
  baseurl_source: declared
  description: 'Heavy Construction Systems Specialists API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Heavy Construction Systems Specialists API
  slug: hcss-api
artifact_total: 12
asyncapis:
- description: ''
  name: Hcss Webhooks
  slug: hcss-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/hcss/rate-limits/hcss-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hcss-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hcss/rules/hcss-rules.yml
  title: ''
  type: Spectral
  url: rules/hcss-rules.yml
- group: design
  href: https://artifacts.apis.io/hcss/json-ld/hcss-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hcss-context.jsonld
- group: design
  href: https://artifacts.apis.io/hcss/vocabulary/hcss-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hcss-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hcss/asyncapi/hcss-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hcss-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hcss/data-model/hcss-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hcss-data-model.yml
- group: design
  href: https://artifacts.apis.io/hcss/conventions/hcss-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hcss-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.hcss.com/
- group: auth
  href: https://artifacts.apis.io/hcss/authentication/hcss-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hcss-authentication.yml
- group: design
  href: https://artifacts.apis.io/hcss/lifecycle/hcss-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hcss-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hcss/conformance/hcss-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hcss-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hcss/well-known/hcss-academy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hcss-academy-security.txt
- group: agent
  href: https://artifacts.apis.io/hcss/well-known/hcss-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hcss-well-known.yml
- group: other
  href: https://artifacts.apis.io/hcss/hosts/hcss-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hcss-hosts.yml
- group: other
  href: https://artifacts.apis.io/hcss/vendors/hcss-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hcss-vendors.yml
- group: build
  href: https://artifacts.apis.io/hcss/packages/hcss-packages.yml
  title: ''
  type: SDKs
  url: packages/hcss-packages.yml
- group: build
  href: https://artifacts.apis.io/hcss/packages/hcss-packages.yml
  title: ''
  type: Packages
  url: packages/hcss-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.hcss.com/
- group: auth
  title: ''
  type: Security
  url: https://www.hcss.com/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hcss.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.hcss.com/press/
- group: other
  title: ''
  type: Leadership
  url: https://www.hcss.com/about-us/leadership/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.hcssapps.com/hcss/docs/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hcssapps.com/hcss/favicon.ico?v=e0a9506e429e
- group: auth
  href: https://artifacts.apis.io/hcss/security/hcss-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hcss-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hcss/security/hcss-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hcss-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hcss.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hcssapps.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hcss.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hcss.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.hcss.com/blog/
coverage:
  checked: '2026-11-15'
  detail: API documentation requires login authentication to access the developer portal.
  evidence:
  - status: 200
    url: https://developer.hcssapps.com/
  reason: auth-required
  state: gated
created: '2026-11-15'
description: Heavy Construction Systems Specialists (HCSS) provides construction software solutions for contractors of all sizes, including estimating, job costing, project management, safety, and fleet maintenance. Based in Houston, Texas, HCSS serves a global customer base across commercial, residential, and infrastructure sectors, offering cloud‑based platforms and mobile field services to improve productivity and compliance.
image: https://www.hcss.com/wp-content/uploads/2026/02/hcss-logo-og-image.png
json_schemas:
- name: GetBusinessunitsBusinessunitidProjectsResponse
  property_count: 3
  slug: hcss-get-businessunits-businessunitid-projects-response
- name: PatchBusinessunitsBusinessunitidProjectsIdRequest
  property_count: 1
  slug: hcss-patch-businessunits-businessunitid-projects-id-request
- name: PatchBusinessunitsBusinessunitidProjectsIdResponse
  property_count: 3
  slug: hcss-patch-businessunits-businessunitid-projects-id-response
jsonld:
- class_count: 3
  name: Hcss Context
  property_count: 4
  slug: hcss-context
layout: provider
modified: '2026-11-15'
name: Heavy Construction Systems Specialists
nav: Providers
network: true
overview: 'Heavy Construction Systems Specialists is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Software, Estimating, Project Management, and Safety.


  The Heavy Construction Systems Specialists catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Heavy Construction Systems Specialists'' developer surface includes authentication, support, pricing, getting-started guide, documentation, engineering blog, and 25 more developer resources.'
random_paper: 33
rate_limits:
- limit_count: 2
  name: Heavy Construction Systems Specialists Rate Limits
  slug: hcss-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Heavy Construction Systems Specialists API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: hcss-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 37.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.3
  coverage:
    artifact_dirs: 24
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 30.7
    developer_ergonomics: 40.7
    discoverability: 71.4
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hcss/hcss-2026-12-08T214020.png
security:
- kind: authentication
  name: Heavy Construction Systems Specialists Authentication
  slug: hcss-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Heavy Construction Systems Specialists Domain Security
  slug: hcss-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Heavy Construction Systems Specialists Trust Center
  slug: hcss-trust-center
  summary_line: SOC 2, GDPR
slug: hcss
tags:
- Construction
- Software
- Estimating
- Project Management
- Safety
- Fleet Maintenance
website: https://hcss.com/
---
