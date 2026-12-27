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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 35.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Trackvia Agentic Access
  operation_count: 21
  slug: trackvia-agentic-access
  summary_line: 21 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.trackvia.com
  baseurl_source: declared
  description: Application operations
  name: Trackvia Apps API
  slug: trackvia-apps-api
- baseURL: https://api.trackvia.com
  baseurl_source: declared
  description: Attachment operations
  name: Trackvia Attachments API
  slug: trackvia-attachments-api
- baseURL: https://api.trackvia.com
  baseurl_source: declared
  description: File operations
  name: Trackvia Files API
  slug: trackvia-files-api
- baseURL: https://api.trackvia.com
  baseurl_source: declared
  description: Microservice operations
  name: Trackvia Integrations API
  slug: trackvia-integrations-api
- baseURL: https://api.trackvia.com
  baseurl_source: declared
  description: Record operations
  name: Trackvia Records API
  slug: trackvia-records-api
- baseURL: https://api.trackvia.com
  baseurl_source: declared
  description: User operations
  name: Trackvia Users API
  slug: trackvia-users-api
- baseURL: https://api.trackvia.com
  baseurl_source: declared
  description: View operations
  name: Trackvia Views API
  slug: trackvia-views-api
artifact_total: 19
asyncapis:
- description: ''
  name: Trackvia Webhooks
  slug: trackvia-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/trackvia/agentic-access/trackvia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trackvia-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/trackvia/rules/trackvia-rules.yml
  title: ''
  type: Spectral
  url: rules/trackvia-rules.yml
- group: design
  href: https://artifacts.apis.io/trackvia/json-ld/trackvia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trackvia-context.jsonld
- group: design
  href: https://artifacts.apis.io/trackvia/vocabulary/trackvia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trackvia-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trackvia/asyncapi/trackvia-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trackvia-webhooks.yml
- group: design
  href: https://artifacts.apis.io/trackvia/data-model/trackvia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trackvia-data-model.yml
- group: operate
  href: https://artifacts.apis.io/trackvia/changelog/trackvia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trackvia-changelog.yml
- group: design
  href: https://artifacts.apis.io/trackvia/conventions/trackvia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trackvia-conventions.yml
- group: auth
  href: https://artifacts.apis.io/trackvia/authentication/trackvia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trackvia-authentication.yml
- group: design
  href: https://artifacts.apis.io/trackvia/errors/trackvia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trackvia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trackvia/conformance/trackvia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trackvia-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trackvia/llms/trackvia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trackvia-llms.txt
- group: agent
  href: https://artifacts.apis.io/trackvia/well-known/trackvia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trackvia-well-known.yml
- group: other
  href: https://artifacts.apis.io/trackvia/hosts/trackvia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trackvia-hosts.yml
- group: other
  href: https://artifacts.apis.io/trackvia/vendors/trackvia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trackvia-vendors.yml
- group: build
  href: https://artifacts.apis.io/trackvia/packages/trackvia-packages.yml
  title: ''
  type: SDKs
  url: packages/trackvia-packages.yml
- group: build
  href: https://artifacts.apis.io/trackvia/packages/trackvia-packages.yml
  title: ''
  type: Packages
  url: packages/trackvia-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.trackvia.com/
- group: operate
  title: ''
  type: Support
  url: https://help.trackvia.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trackvia.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trackvia.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://trackvia.com/press/
- group: company
  title: ''
  type: Blog
  url: https://trackvia.com/resources/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.trackvia.com/api-development/swagger/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.trackvia.com/getting-started-with-the-api/api-keys/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.trackvia.com/
- group: auth
  href: https://artifacts.apis.io/trackvia/security/trackvia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trackvia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trackvia.com
created: '2026-12-23'
description: TrackVia provides a low-code, cloud‑based platform for field operations and workflow automation. It enables organizations to build custom applications, automate processes, and integrate data across mobile, web, and AI interfaces. The solution supports work order management, crew and vendor coordination, asset and site operations, safety and compliance, inventory control, field inspection, preventive maintenance, and AI‑driven assistance, serving industries such as manufacturing, construction, government, public works, healthcare, and education.
image: https://trackvia.com/assets/img/social/home.jpg
json_schemas:
- name: OpenApiMicroserviceResponse
  property_count: 0
  slug: trackvia-open-api-microservice-response
- name: OpenApiRecordCreateRequest
  property_count: 0
  slug: trackvia-open-api-record-create-request
- name: OpenApiRecordQueryResponse
  property_count: 3
  slug: trackvia-open-api-record-query-response
- name: OpenApiRecordUpdateRequest
  property_count: 0
  slug: trackvia-open-api-record-update-request
- name: OpenApiRecordWithFieldsResponse
  property_count: 2
  slug: trackvia-open-api-record-with-fields-response
- name: OpenApiViewListElementResponse
  property_count: 0
  slug: trackvia-open-api-view-list-element-response
jsonld:
- class_count: 2
  name: Trackvia Context
  property_count: 3
  slug: trackvia-context
layout: provider
modified: '2026-12-23'
name: Trackvia
nav: Providers
network: true
overview: 'Trackvia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Apps API, Attachments API, Files API, and 4 more. Tagged areas include Low-Code, field operations software, Workflow Automation, Asset Management, and Work Order Management.


  The Trackvia catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Trackvia''s developer surface includes changelog, authentication, support, engineering blog, API reference, getting-started guide, documentation, and 21 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Trackvia API Rules
  rule_count: 57
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 3
  slug: trackvia-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.53
  coverage:
    artifact_dirs: 23
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 62.7
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Trackvia Authentication
  slug: trackvia-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Trackvia Domain Security
  slug: trackvia-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: trackvia
tags:
- Low-Code
- field operations software
- Workflow Automation
- Asset Management
- Work Order Management
- safety compliance
- Inventory Control
- Artificial Intelligence
website: https://trackvia.com
---
