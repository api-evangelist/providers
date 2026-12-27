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
    auth_clarity: served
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
    operation_distinctiveness: false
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
  score: 21.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: OpenSolar API provides endpoints to run the whole solar stack, including shop, design, finance, and partner services.
  name: OpenSolar API
  slug: opensolar-api-2
- baseURL: https://api.opensolar.com
  baseurl_source: declared
  description: Opensolar API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: Opensolar API
  slug: opensolar-api
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/opensolar/rate-limits/opensolar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opensolar-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/opensolar/rules/opensolar-rules.yml
  title: ''
  type: Spectral
  url: rules/opensolar-rules.yml
- group: design
  href: https://artifacts.apis.io/opensolar/json-ld/opensolar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opensolar-context.jsonld
- group: design
  href: https://artifacts.apis.io/opensolar/vocabulary/opensolar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opensolar-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/opensolar/data-model/opensolar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opensolar-data-model.yml
- group: design
  href: https://artifacts.apis.io/opensolar/conventions/opensolar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opensolar-conventions.yml
- group: auth
  href: https://artifacts.apis.io/opensolar/authentication/opensolar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opensolar-authentication.yml
- group: design
  href: https://artifacts.apis.io/opensolar/conformance/opensolar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opensolar-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opensolar/well-known/opensolar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opensolar-well-known.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.opensolar.com/trust-center/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.opensolar.com/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://support.opensolar.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.opensolar.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.opensolar.com/post/news
- group: company
  title: ''
  type: Blog
  url: https://www.opensolar.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.opensolar.com/
- group: other
  href: https://artifacts.apis.io/opensolar/hosts/opensolar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opensolar-hosts.yml
- group: other
  href: https://artifacts.apis.io/opensolar/vendors/opensolar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opensolar-vendors.yml
- group: auth
  href: https://artifacts.apis.io/opensolar/security/opensolar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opensolar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.opensolar.com
coverage:
  checked: '2026-12-18'
  detail: OpenSolar API page shows features but no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.opensolar.com/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: 'Opensolar is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://i0.wp.com/www.opensolar.com/wp-content/uploads/2024/07/OpenSolar-logo-for-WP.png?fit=1200%2C675&quality=80&ssl=1
json_schemas:
- name: GetApiOrgsOrgidCostingsIdResponse
  property_count: 88
  slug: opensolar-get-api-orgs-orgid-costings-id-response
- name: GetApiOrgsOrgidRolesIdResponse
  property_count: 24
  slug: opensolar-get-api-orgs-orgid-roles-id-response
- name: GetApiOrgsOrgidSystemsIdResponse
  property_count: 32
  slug: opensolar-get-api-orgs-orgid-systems-id-response
jsonld:
- class_count: 3
  name: Opensolar Context
  property_count: 138
  slug: opensolar-context
layout: provider
modified: '2026-12-17'
name: Opensolar
nav: Providers
network: true
overview: 'Opensolar is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Solar Design, Project Management, Finance Integration, Marketplace, and Supplier Services.


  The Opensolar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Opensolar''s developer surface includes authentication, support, engineering blog, documentation, and 16 more developer resources.'
random_paper: 19
rate_limits:
- limit_count: 26
  name: Opensolar Rate Limits
  slug: opensolar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Opensolar API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: opensolar-rules
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 28.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.54
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 27.9
    discoverability: 50.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Opensolar Authentication
  slug: opensolar-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Opensolar Domain Security
  slug: opensolar-domain-security
  summary_line: TLSv1.3 · DMARC
slug: opensolar
tags:
- Solar Design
- Project Management
- Finance Integration
- Marketplace
- Supplier Services
- CRM
website: https://www.opensolar.com
---
