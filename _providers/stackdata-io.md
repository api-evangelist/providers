---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 3
  name: StackData Agentic Access
  operation_count: 51
  slug: stackdata-io-agentic-access
  summary_line: 51 operations · 25 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.stackdata.io
  baseurl_source: declared
  description: Usage, the signed-in user's profile, API key, and settings.
  name: StackData Account API
  slug: stackdata-io-account-api
- baseURL: https://api.stackdata.io
  baseurl_source: declared
  description: Sign up, sign in (email or OAuth), sessions. Cookie or Bearer token.
  name: StackData Auth API
  slug: stackdata-io-auth-api
- baseURL: https://api.stackdata.io
  baseurl_source: declared
  description: Saved boards of answer-cards, owner-scoped by key. Pure DB, never metered.
  name: StackData Boards API
  slug: stackdata-io-boards-api
- baseURL: https://api.stackdata.io
  baseurl_source: declared
  description: Find datasets and see what the catalog covers. Not metered.
  name: StackData Discovery API
  slug: stackdata-io-discovery-api
- baseURL: https://api.stackdata.io
  baseurl_source: declared
  description: Server-side chart export with tier-enforced watermark.
  name: StackData Export API
  slug: stackdata-io-export-api
- baseURL: https://api.stackdata.io
  baseurl_source: declared
  description: The API as Model Context Protocol tools, one endpoint.
  name: StackData MCP API
  slug: stackdata-io-mcp-api
- baseURL: https://api.stackdata.io
  baseurl_source: declared
  description: Turn a question into a plan, a table, or a chart. Metered.
  name: StackData Resolution API
  slug: stackdata-io-resolution-api
- baseURL: https://api.stackdata.io
  baseurl_source: declared
  description: Whole tables from corpora we host (censuses, yearbooks). Metered like data.
  name: StackData Stored tables API
  slug: stackdata-io-stored-tables-api
- baseURL: https://api.stackdata.io
  baseurl_source: declared
  description: Health and cache state.
  name: StackData System API
  slug: stackdata-io-system-api
- baseURL: https://api.stackdata.io
  baseurl_source: declared
  description: As-of duty lookup, four jurisdictions, citations included. Metered like data.
  name: StackData Tariffs API
  slug: stackdata-io-tariffs-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/stackdata-io/capabilities/stackdata-io-capability-edges.yml
  title: StackData Business Capability Map
  type: CapabilityMap
  url: capabilities/stackdata-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stackdata-io/agentic-access/stackdata-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stackdata-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/stackdata-io/plans/stackdata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stackdata-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stackdata-io/rules/stackdata-io-rules.yml
  title: ''
  type: Spectral
  url: rules/stackdata-io-rules.yml
- group: design
  href: https://artifacts.apis.io/stackdata-io/json-ld/stackdata-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stackdata-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/stackdata-io/vocabulary/stackdata-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stackdata-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stackdata-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stackdata-io/data-model/stackdata-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stackdata-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/stackdata-io/errors/stackdata-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stackdata-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stackdata-io/conformance/stackdata-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stackdata-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stackdata-io/llms/stackdata-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stackdata-io-llms.txt
- group: other
  href: https://artifacts.apis.io/stackdata-io/hosts/stackdata-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stackdata-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/stackdata-io/vendors/stackdata-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stackdata-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stackdata-io/authentication/stackdata-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stackdata-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stackdata-io/security/stackdata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stackdata-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stackdata.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.stackdata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api.stackdata.io/doc
- group: docs
  title: ''
  type: APIReference
  url: https://api.stackdata.io/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://stackdata.io/pricing.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stackdata.io/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stackdata.io/privacy.html
- group: operate
  title: ''
  type: Contact
  url: https://stackdata.io/contact.html
created: '2026-11-25'
description: StackData provides a public data platform that aggregates government and public datasets from statistical offices, ministries, agencies, and city governments. It offers a searchable catalog, methods to query datasets, and traces each data point back to its original source, including raw values and licensing information. Users can ask questions or retrieve specific series, receiving structured tables with provenance, while the service supports payment via the x402 standard for premium data. The platform emphasizes transparency, open access, and comprehensive coverage across categories such as public finance, justice, agriculture, education, and more.
image: https://stackdata.io/og-image.png
json_schemas:
- name: CatalogResponse
  property_count: 6
  slug: stackdata-io-catalog-response
- name: DataResponse
  property_count: 12
  slug: stackdata-io-data-response
- name: Dataset
  property_count: 15
  slug: stackdata-io-dataset
- name: POST /v1/series request
  property_count: 4
  slug: stackdata-io-series-request
- name: SeriesResponse
  property_count: 12
  slug: stackdata-io-series-response
- name: Structure
  property_count: 13
  slug: stackdata-io-structure
jsonld:
- class_count: 25
  name: Stackdata Io Context
  property_count: 98
  slug: stackdata-io-context
layout: provider
modified: '2026-11-25'
name: StackData
nav: Providers
network: true
overview: 'StackData publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Auth API, Boards API, and 7 more. Tagged areas include Data, Public Data, Government, and Platform.


  The StackData catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StackData''s developer surface includes authentication, documentation, API reference, pricing, and 19 more developer resources.'
plans:
- name: StackData Plans Pricing
  plan_count: 4
  slug: stackdata-io-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: StackData API Rules
  rule_count: 64
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 9
  slug: stackdata-io-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 13.3
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.82
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 70.5
    developer_ergonomics: 39.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: StackData Authentication
  slug: stackdata-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: StackData Domain Security
  slug: stackdata-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: stackdata-io-auth-register-and-verify
  slug: stackdata-io-auth-register-and-verify
  url: https://artifacts.apis.io/stackdata-io/skills/stackdata-io-auth-register-and-verify.md
- name: stackdata-io-create-board-with-items
  slug: stackdata-io-create-board-with-items
  url: https://artifacts.apis.io/stackdata-io/skills/stackdata-io-create-board-with-items.md
- name: stackdata-io-resolution-workflow
  slug: stackdata-io-resolution-workflow
  url: https://artifacts.apis.io/stackdata-io/skills/stackdata-io-resolution-workflow.md
- name: stackdata-io-update-account-profile
  slug: stackdata-io-update-account-profile
  url: https://artifacts.apis.io/stackdata-io/skills/stackdata-io-update-account-profile.md
slug: stackdata-io
tags:
- Data
- Public Data
- Government
- Platform
website: https://stackdata.io/
---
