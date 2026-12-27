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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: QRFLOW.codes Agentic Access
  operation_count: 23
  slug: qrflow-codes-agentic-access
  summary_line: 23 operations · 10 acting
api_count: 1
apis:
- baseURL: https://qrflow.codes/api/v1
  baseurl_source: declared
  description: The account API from QRFLOW.codes — 1 operation(s) for account.
  name: QRFLOW.codes Account API
  slug: qrflow-codes-account-api
- baseURL: https://qrflow.codes/api/v1
  baseurl_source: declared
  description: The analytics API from QRFLOW.codes — 1 operation(s) for analytics.
  name: QRFLOW.codes Analytics API
  slug: qrflow-codes-analytics-api
- baseURL: https://qrflow.codes/api/v1
  baseurl_source: declared
  description: The catalog API from QRFLOW.codes — 2 operation(s) for catalog.
  name: QRFLOW.codes Catalog API
  slug: qrflow-codes-catalog-api
- baseURL: https://qrflow.codes/api/v1
  baseurl_source: declared
  description: The codes API from QRFLOW.codes — 6 operation(s) for codes.
  name: QRFLOW.codes Codes API
  slug: qrflow-codes-codes-api
- baseURL: https://qrflow.codes/api/v1
  baseurl_source: declared
  description: The domains API from QRFLOW.codes — 1 operation(s) for domains.
  name: QRFLOW.codes Domains API
  slug: qrflow-codes-domains-api
- baseURL: https://qrflow.codes/api/v1
  baseurl_source: declared
  description: GS1 Digital Link product codes for retail packaging. Business plan.
  name: QRFLOW.codes Products API
  slug: qrflow-codes-products-api
- baseURL: https://qrflow.codes/api/v1
  baseurl_source: declared
  description: The webhooks API from QRFLOW.codes — 2 operation(s) for webhooks.
  name: QRFLOW.codes Webhooks API
  slug: qrflow-codes-webhooks-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/qrflow-codes/agentic-access/qrflow-codes-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qrflow-codes-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/qrflow-codes/rules/qrflow-codes-rules.yml
  title: ''
  type: Spectral
  url: rules/qrflow-codes-rules.yml
- group: design
  href: https://artifacts.apis.io/qrflow-codes/json-ld/qrflow-codes-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/qrflow-codes-context.jsonld
- group: design
  href: https://artifacts.apis.io/qrflow-codes/vocabulary/qrflow-codes-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qrflow-codes-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/qrflow-codes/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/qrflow-codes/data-model/qrflow-codes-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qrflow-codes-data-model.yml
- group: design
  href: https://artifacts.apis.io/qrflow-codes/errors/qrflow-codes-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qrflow-codes-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qrflow-codes/conformance/qrflow-codes-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qrflow-codes-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qrflow-codes/llms/qrflow-codes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qrflow-codes-llms.txt
- group: agent
  href: https://artifacts.apis.io/qrflow-codes/well-known/qrflow-codes-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qrflow-codes-well-known.yml
- group: other
  href: https://artifacts.apis.io/qrflow-codes/hosts/qrflow-codes-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qrflow-codes-hosts.yml
- group: other
  href: https://artifacts.apis.io/qrflow-codes/vendors/qrflow-codes-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qrflow-codes-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qrflow-codes/scopes/qrflow-codes-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/qrflow-codes-scopes.yml
- group: auth
  href: https://artifacts.apis.io/qrflow-codes/authentication/qrflow-codes-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qrflow-codes-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qrflow-codes/security/qrflow-codes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qrflow-codes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qrflow.codes/
- group: company
  title: ''
  type: About
  url: https://qrflow.codes/about
- group: commercial
  title: ''
  type: Pricing
  url: https://qrflow.codes/pricing
- group: company
  title: ''
  type: Blog
  url: https://qrflow.codes/blog
- group: docs
  title: ''
  type: Documentation
  url: https://qrflow.codes/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qrflow.codes/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qrflow.codes/privacy
created: '2026-11-22'
description: QRFLOW.codes provides a free QR code generator with dynamic, editable QR codes, premium plans starting at $4/month, and business features including API access, custom domains, and bulk generation. Based in Las Vegas, the service targets small businesses, events, and marketers seeking affordable, customizable QR solutions.
json_schemas:
- name: Code
  property_count: 25
  slug: qrflow-codes-code
- name: CreateCode
  property_count: 9
  slug: qrflow-codes-create-code
- name: ProductScans
  property_count: 8
  slug: qrflow-codes-product-scans
- name: Product
  property_count: 9
  slug: qrflow-codes-product
- name: SetProductLink
  property_count: 5
  slug: qrflow-codes-set-product-link
- name: UpdateCode
  property_count: 11
  slug: qrflow-codes-update-code
jsonld:
- class_count: 13
  name: Qrflow Codes Context
  property_count: 75
  slug: qrflow-codes-context
layout: provider
modified: '2026-11-22'
name: QRFLOW.codes
nav: Providers
network: true
overview: 'QRFLOW.codes publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Analytics API, Catalog API, and 4 more. Tagged areas include QR Codes, Dynamic QR, and Software-as-a-Service.


  The QRFLOW.codes catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  QRFLOW.codes'' developer surface includes authentication, pricing, engineering blog, documentation, and 18 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: QRFLOW.codes API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 3
  slug: qrflow-codes-rules
scopes:
- name: QRFLOW.codes Scopes
  scope_count: 6
  slug: qrflow-codes-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.45
  coverage:
    artifact_dirs: 23
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 73.0
    developer_ergonomics: 25.0
    discoverability: 60.7
    operational_transparency: 0.0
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
  previous_composite: 38.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: QRFLOW.codes Authentication
  slug: qrflow-codes-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: QRFLOW.codes Domain Security
  slug: qrflow-codes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: qrflow-codes-create-and-fetch-image
  slug: qrflow-codes-create-and-fetch-image
  url: https://artifacts.apis.io/qrflow-codes/skills/qrflow-codes-create-and-fetch-image.md
- name: qrflow-codes-webhook-setup
  slug: qrflow-codes-webhook-setup
  url: https://artifacts.apis.io/qrflow-codes/skills/qrflow-codes-webhook-setup.md
slug: qrflow-codes
tags:
- QR Codes
- Dynamic QR
- Software-as-a-Service
website: https://qrflow.codes/
---
