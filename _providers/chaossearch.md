---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: platform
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://<chaossearch
  baseurl_source: declared
  description: The Bulkexport API from ChaosSearch — 1 operation(s) for bulkexport.
  name: ChaosSearch Bulkexport API
  slug: chaossearch-bulkexport-api
- baseURL: https://<chaossearch
  baseurl_source: declared
  description: The ChaosSearch API API from ChaosSearch — 1 operation(s) for chaossearch api.
  name: ChaosSearch ChaosSearch API
  slug: chaossearch-chaossearch-api-api
- baseURL: https://<chaossearch
  baseurl_source: declared
  description: The User API from ChaosSearch — 2 operation(s) for user.
  name: ChaosSearch User API
  slug: chaossearch-user-api
artifact_total: 16
common:
- group: commercial
  href: https://artifacts.apis.io/chaossearch/plans/chaossearch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chaossearch-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chaossearch/rules/chaossearch-rules.yml
  title: ''
  type: Spectral
  url: rules/chaossearch-rules.yml
- group: design
  href: https://artifacts.apis.io/chaossearch/json-ld/chaossearch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chaossearch-context.jsonld
- group: design
  href: https://artifacts.apis.io/chaossearch/vocabulary/chaossearch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chaossearch-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/chaossearch/data-model/chaossearch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chaossearch-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.chaossearch.io/security
- group: auth
  href: https://artifacts.apis.io/chaossearch/authentication/chaossearch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chaossearch-authentication.yml
- group: design
  href: https://artifacts.apis.io/chaossearch/conformance/chaossearch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chaossearch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chaossearch/llms/chaossearch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chaossearch-llms.txt
- group: other
  href: https://artifacts.apis.io/chaossearch/hosts/chaossearch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chaossearch-hosts.yml
- group: other
  href: https://artifacts.apis.io/chaossearch/vendors/chaossearch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chaossearch-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chaossearch.io/legal/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chaossearch.io/
- group: auth
  title: ''
  type: Security
  url: https://www.chaossearch.io/security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.chaossearch.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.chaossearch.io/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.chaossearch.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.chaossearch.io/docs/quick-start-guide
- group: docs
  title: ''
  type: Documentation
  url: https://docs.chaossearch.io/
- group: auth
  href: https://artifacts.apis.io/chaossearch/security/chaossearch-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/chaossearch-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/chaossearch/security/chaossearch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chaossearch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chaossearch/security/chaossearch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chaossearch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.chaossearch.io/
- group: commercial
  href: https://artifacts.apis.io/chaossearch/terms/chaossearch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chaossearch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chaossearch/compliance/chaossearch-compliance.yml
  title: ''
  type: Attestations
  url: compliance/chaossearch-compliance.yml
- group: other
  href: https://artifacts.apis.io/chaossearch/eligibility/chaossearch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chaossearch-eligibility.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://docs.chaossearch.io/mcp
  - status: 403
    url: https://www.chaossearch.io/mcp
  - status: 200
    url: https://www.chaossearch.io/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: partner-login
  state: gated
created: '2026-10-08'
description: ChaosSearch provides a live analytics platform that transforms cloud storage into a searchable, SQL‑enabled and generative‑AI‑ready analytical database. It enables customers to ingest streaming data at scale, perform real‑time search, visualizations, and advanced analytics without managing infrastructure. The service supports integrations with AWS, Azure, and GCP, offering fast query performance and flexible data retention for operational and business use cases.
finops:
- has_sources: true
  method: derived
  name: ChaosSearch Finops
  primary_unit: subscription
  service_category: ''
  slug: chaossearch-finops
  template: false
image: https://www.chaossearch.io/hubfs/Homepage%20Header%20Graphic.png
json_schemas:
- name: GetUserGroupsResponse
  property_count: 3
  slug: chaossearch-get-user-groups-response
- name: PostBulkexportStatusRequest
  property_count: 1
  slug: chaossearch-post-bulkexport-status-request
- name: PostRequest
  property_count: 4
  slug: chaossearch-post-request
- name: PostUserLoginRequest
  property_count: 4
  slug: chaossearch-post-user-login-request
- name: PostUserLoginResponse
  property_count: 1
  slug: chaossearch-post-user-login-response
jsonld:
- class_count: 5
  name: Chaossearch Context
  property_count: 8
  slug: chaossearch-context
layout: provider
modified: '2026-10-08'
name: ChaosSearch
nav: Providers
network: true
overview: 'ChaosSearch is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Bulkexport API, ChaosSearch API, and User API. Tagged areas include Analytics, Observability, Security, Data Lake, and Cloud Storage.


  The ChaosSearch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ChaosSearch''s developer surface includes authentication, pricing, engineering blog, API reference, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: ChaosSearch Plans Pricing
  plan_count: 3
  slug: chaossearch-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: ChaosSearch API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: chaossearch-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.97
  coverage:
    artifact_dirs: 24
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 27.9
    discoverability: 78.6
    operational_transparency: 23.8
  previous_composite: 42.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chaossearch/chaossearch-2026-11-03T123842.png
security:
- kind: authentication
  name: ChaosSearch Authentication
  slug: chaossearch-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ChaosSearch Domain Security
  slug: chaossearch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ChaosSearch Vulnerability Disclosure
  slug: chaossearch-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: ChaosSearch Trust Center
  slug: chaossearch-trust-center
  summary_line: HIPAA, GDPR
slug: chaossearch
tags:
- Analytics
- Observability
- Security
- Data Lake
- Cloud Storage
- ELK
website: https://www.chaossearch.io/
---
