---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://{your-domain}/api
  baseurl_source: declared
  description: 'Webmecanik Automation API as documented publicly: 37 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document. Base URL is templated per cu'
  name: Webmecanik Automation API
  slug: webmecanik-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/webmecanik/capabilities/webmecanik-capability-edges.yml
  title: Webmecanik Business Capability Map
  type: CapabilityMap
  url: capabilities/webmecanik-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/webmecanik/rate-limits/webmecanik-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/webmecanik-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/webmecanik/plans/webmecanik-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webmecanik-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/webmecanik/rules/webmecanik-rules.yml
  title: ''
  type: Spectral
  url: rules/webmecanik-rules.yml
- group: design
  href: https://artifacts.apis.io/webmecanik/json-ld/webmecanik-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webmecanik-context.jsonld
- group: design
  href: https://artifacts.apis.io/webmecanik/vocabulary/webmecanik-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/webmecanik-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/webmecanik/data-model/webmecanik-data-model.yml
  title: ''
  type: DataModel
  url: data-model/webmecanik-data-model.yml
- group: auth
  href: https://artifacts.apis.io/webmecanik/authentication/webmecanik-authentication.yml
  title: ''
  type: Authentication
  url: authentication/webmecanik-authentication.yml
- group: design
  href: https://artifacts.apis.io/webmecanik/errors/webmecanik-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/webmecanik-error-codes.yml
- group: design
  href: https://artifacts.apis.io/webmecanik/conformance/webmecanik-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webmecanik-conformance.yml
- group: agent
  href: https://artifacts.apis.io/webmecanik/well-known/webmecanik-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webmecanik-well-known.yml
- group: other
  href: https://artifacts.apis.io/webmecanik/hosts/webmecanik-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webmecanik-hosts.yml
- group: build
  href: https://artifacts.apis.io/webmecanik/packages/webmecanik-packages.yml
  title: ''
  type: SDKs
  url: packages/webmecanik-packages.yml
- group: build
  href: https://artifacts.apis.io/webmecanik/packages/webmecanik-packages.yml
  title: ''
  type: Packages
  url: packages/webmecanik-packages.yml
- group: auth
  href: https://artifacts.apis.io/webmecanik/security/webmecanik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webmecanik-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.webmecanik.com/automation/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.webmecanik.com/automation/
- group: company
  title: ''
  type: Blog
  url: https://www.webmecanik.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.webmecanik.com/support/
- group: start
  title: ''
  type: Login
  url: https://my.webmecanik.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.webmecanik.com/mentions-legales/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.webmecanik.com/tarifs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Webmecanik
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/orgs/Webmecanik/projects/49
- group: company
  title: ''
  type: Website
  url: https://www.webmecanik.com/
created: '2026-11-24'
description: Webmecanik is a French all-in-one CRM and marketing automation software company (Webmecanik Automation and Webmecanik Pipeline). Webmecanik Automation exposes a documented REST API (version 5.3.3) under the /api path of each customer instance, secured with OAuth 2.0 (client credentials and authorization code), covering contacts, companies, segments, campaigns, emails, SMS, forms, pages, assets, custom objects, webhooks, reports and stats.
image: https://www.webmecanik.com/wp-content/uploads/2026/02/Frame-1000009287-1.jpg
json_schemas:
- name: GetCampaignsIdContactsResponse
  property_count: 1
  slug: webmecanik-get-campaigns-id-contacts-response
- name: GetCompaniesResponse
  property_count: 1
  slug: webmecanik-get-companies-response
- name: GetContactsIdResponse
  property_count: 1
  slug: webmecanik-get-contacts-id-response
- name: GetContactsResponse
  property_count: 1
  slug: webmecanik-get-contacts-response
- name: PostContactsBatchNewRequest
  property_count: 3
  slug: webmecanik-post-contacts-batch-new-request
- name: PostContactsNewRequest
  property_count: 2
  slug: webmecanik-post-contacts-new-request
jsonld:
- class_count: 26
  name: Webmecanik Context
  property_count: 9
  slug: webmecanik-context
layout: provider
modified: '2026-11-24'
name: Webmecanik
nav: Providers
network: true
overview: 'Webmecanik is listed with 1 API on the [APIs.io](https://apis.io/) network: Automation API. Tagged areas include Company, Marketing Automation, CRM, Email Marketing, and Lead Management.


  The Webmecanik catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Webmecanik''s developer surface includes authentication, documentation, engineering blog, support, pricing, and 20 more developer resources.'
plans:
- name: Webmecanik Plans Pricing
  plan_count: 2
  slug: webmecanik-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Webmecanik Rate Limits
  slug: webmecanik-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Webmecanik API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 3
  slug: webmecanik-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 37.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.4
  coverage:
    artifact_dirs: 22
    catalog_earned: 75.8
    catalog_earned_first_party: 16.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 26.0
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.4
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
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Webmecanik Authentication
  slug: webmecanik-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Webmecanik Domain Security
  slug: webmecanik-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: webmecanik
tags:
- Company
- Marketing Automation
- CRM
- Email Marketing
- Lead Management
- Webhook
- OAuth
website: https://www.webmecanik.com/
---
