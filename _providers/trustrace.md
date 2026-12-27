---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: TrusTrace Agentic Access
  operation_count: 35
  slug: trustrace-agentic-access
  summary_line: 35 operations · 21 acting
api_count: 2
apis:
- baseURL: https://api.trustrace.com/partners/v3
  baseurl_source: declared
  description: The Company Settings API from TrusTrace, for company settings.
  name: TrusTrace Company Settings API
  slug: trustrace-company-settings-api
- baseURL: https://api.trustrace.com/partners/v3
  baseurl_source: declared
  description: All about your custom risk entities
  name: TrusTrace Custom Risk Entities API
  slug: trustrace-custom-risk-entities-api
- baseURL: https://api.trustrace.com/partners/v3
  baseurl_source: declared
  description: All about your data collections
  name: TrusTrace Data Collection Requests API
  slug: trustrace-data-collection-requests-api
- baseURL: https://api.trustrace.com/partners/v3
  baseurl_source: declared
  description: All about your facilities
  name: TrusTrace Facilities API
  slug: trustrace-facilities-api
- baseURL: https://api.trustrace.com/partners/v3
  baseurl_source: declared
  description: The Get Api Key Info API from TrusTrace, for get api key info.
  name: TrusTrace Get Api Key Info API
  slug: trustrace-get-api-key-info-api
- baseURL: https://api.trustrace.com/partners/v3
  baseurl_source: declared
  description: To check connection
  name: TrusTrace Health API
  slug: trustrace-health-api
- baseURL: https://api.trustrace.com/partners/v3
  baseurl_source: declared
  description: All about your managed facilities
  name: TrusTrace Managed Facilities API
  slug: trustrace-managed-facilities-api
- baseURL: https://api.trustrace.com/partners/v3
  baseurl_source: declared
  description: All about your raw materials
  name: TrusTrace Materials API
  slug: trustrace-materials-api
- baseURL: https://api.trustrace.com/partners/v3
  baseurl_source: declared
  description: The Metadata API from TrusTrace, for metadata.
  name: TrusTrace Metadata API
  slug: trustrace-metadata-api
- baseURL: https://api.trustrace.com/partners/v3
  baseurl_source: declared
  description: All about your Purchase Orders
  name: TrusTrace Purchase Orders API
  slug: trustrace-purchase-orders-api
- baseURL: https://api.trustrace.com/partners/v3
  baseurl_source: declared
  description: All about your styles
  name: TrusTrace Styles API
  slug: trustrace-styles-api
- baseURL: https://api.trustrace.com/partners/v3
  baseurl_source: declared
  description: Manage facilities created by your suppliers, identified by their supplier reference Facility UID
  name: TrusTrace Supplier Facilities API
  slug: trustrace-supplier-facilities-api
- baseURL: https://api.trustrace.com/partners/v3
  baseurl_source: declared
  description: All about your Suppliers
  name: TrusTrace Suppliers API
  slug: trustrace-suppliers-api
- baseURL: https://api.trustrace.com/partners/v3
  baseurl_source: declared
  description: All about your user management
  name: TrusTrace Users API
  slug: trustrace-users-api
artifact_total: 35
common:
- group: agent
  href: https://artifacts.apis.io/trustrace/agentic-access/trustrace-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trustrace-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/trustrace/rate-limits/trustrace-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trustrace-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/trustrace/rules/trustrace-rules.yml
  title: ''
  type: Spectral
  url: rules/trustrace-rules.yml
- group: design
  href: https://artifacts.apis.io/trustrace/json-ld/trustrace-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trustrace-context.jsonld
- group: design
  href: https://artifacts.apis.io/trustrace/vocabulary/trustrace-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trustrace-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trustrace/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trustrace/data-model/trustrace-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trustrace-data-model.yml
- group: operate
  href: https://artifacts.apis.io/trustrace/changelog/trustrace-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trustrace-changelog.yml
- group: design
  href: https://artifacts.apis.io/trustrace/conventions/trustrace-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trustrace-conventions.yml
- group: start
  href: https://artifacts.apis.io/trustrace/sandbox/trustrace-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/trustrace-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/trustrace/lifecycle/trustrace-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/trustrace-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trustrace/lifecycle/trustrace-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trustrace-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trustrace/errors/trustrace-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/trustrace-error-codes.yml
- group: design
  href: https://artifacts.apis.io/trustrace/errors/trustrace-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trustrace-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trustrace/conformance/trustrace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trustrace-conformance.yml
- group: other
  href: https://artifacts.apis.io/trustrace/overlays/trustrace-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trustrace-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/trustrace/llms/trustrace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trustrace-llms.txt
- group: auth
  href: https://artifacts.apis.io/trustrace/well-known/trustrace-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trustrace-app-security.txt
- group: agent
  href: https://artifacts.apis.io/trustrace/well-known/trustrace-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trustrace-well-known.yml
- group: other
  href: https://artifacts.apis.io/trustrace/hosts/trustrace-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trustrace-hosts.yml
- group: build
  href: https://artifacts.apis.io/trustrace/integrations/trustrace-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trustrace-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trustrace/vendors/trustrace-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trustrace-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trustrace.com/
- group: company
  title: ''
  type: Newsroom
  url: https://trustrace.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://trustrace.com/guides
- group: auth
  href: https://artifacts.apis.io/trustrace/authentication/trustrace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trustrace-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trustrace/security/trustrace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustrace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trustrace.com/
- group: start
  title: ''
  type: Login
  url: https://app.trustrace.com/
- group: company
  title: ''
  type: Blog
  url: https://trustrace.com/knowledge-hub
- group: operate
  title: ''
  type: Support
  url: https://trustrace.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trustrace.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trustrace.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trustrace/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/trustrace
created: '2026-12-24'
description: TrusTrace is a Stockholm-headquartered software-as-a-service company, founded in 2016, that provides a compliance, risk and responsible sourcing platform for brands and suppliers. Its platform covers supply chain mapping, product and material traceability, risk and due diligence, and supply chain intelligence. Brands use it to collect supplier data once and reuse it for regulations such as CSRD, CSDDD, deforestation rules, forced-labor prevention, conflict minerals, packaging EPR and Digital Product Passports. The company says the platform runs on an open API for integration with existing workflows.
image: https://trustrace.com/hubfs/tt-web-favicon.jpg
json_schemas:
- name: Facility
  property_count: 17
  slug: trustrace-facility
- name: ManagedFacilityCreateRequest
  property_count: 16
  slug: trustrace-managed-facility-create-request
- name: Material
  property_count: 20
  slug: trustrace-material
- name: PurchaseOrder
  property_count: 10
  slug: trustrace-purchase-order
- name: Style
  property_count: 17
  slug: trustrace-style
- name: Supplier
  property_count: 14
  slug: trustrace-supplier
jsonld:
- class_count: 47
  name: Trustrace Context
  property_count: 117
  slug: trustrace-context
layout: provider
modified: '2026-12-24'
name: TrusTrace
nav: Providers
network: true
overview: 'TrusTrace publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Company Settings API, Custom Risk Entities API, Data Collection Requests API, and 11 more. Tagged areas include Company, Supply Chain, Traceability, Compliance, and Sustainability.


  The TrusTrace catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TrusTrace''s developer surface includes changelog, sandbox, documentation, authentication, engineering blog, support, and 29 more developer resources.'
plans:
- name: TrusTrace Plans Pricing
  plan_count: 0
  slug: trustrace-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: TrusTrace Rate Limits
  slug: trustrace-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: TrusTrace API Rules
  rule_count: 53
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 6
  slug: trustrace-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.94
  coverage:
    artifact_dirs: 28
    catalog_earned: 67.2
    catalog_earned_first_party: 8.0
    catalog_gap: 47.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 63.5
    developer_ergonomics: 36.6
    discoverability: 85.7
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TrusTrace Authentication
  slug: trustrace-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: TrusTrace Domain Security
  slug: trustrace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 8
skills:
- name: trustrace-create-and-fetch-user
  slug: trustrace-create-and-fetch-user
  url: https://artifacts.apis.io/trustrace/skills/trustrace-create-and-fetch-user.md
- name: trustrace-create-get-update-supplier
  slug: trustrace-create-get-update-supplier
  url: https://artifacts.apis.io/trustrace/skills/trustrace-create-get-update-supplier.md
- name: trustrace-create-material
  slug: trustrace-create-material
  url: https://artifacts.apis.io/trustrace/skills/trustrace-create-material.md
- name: trustrace-facility-create-and-retrieve
  slug: trustrace-facility-create-and-retrieve
  url: https://artifacts.apis.io/trustrace/skills/trustrace-facility-create-and-retrieve.md
- name: trustrace-launch-data-collection
  slug: trustrace-launch-data-collection
  url: https://artifacts.apis.io/trustrace/skills/trustrace-launch-data-collection.md
- name: trustrace-manage-custom-risk-entities
  slug: trustrace-manage-custom-risk-entities
  url: https://artifacts.apis.io/trustrace/skills/trustrace-manage-custom-risk-entities.md
- name: trustrace-manage-facility
  slug: trustrace-manage-facility
  url: https://artifacts.apis.io/trustrace/skills/trustrace-manage-facility.md
- name: trustrace-sync-supply-chain-entity
  slug: trustrace-sync-supply-chain-entity
  url: https://artifacts.apis.io/trustrace/skills/trustrace-sync-supply-chain-entity.md
slug: trustrace
tags:
- Company
- Supply Chain
- Traceability
- Compliance
- Sustainability
- Responsible Sourcing
- Risk Management
- Software-as-a-Service
website: https://trustrace.com/
---
