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
  band: agent-aware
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
    error_semantics: false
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: PopSQL Agentic Access
  operation_count: 13
  slug: popsql-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.popsql.com/v1
  baseurl_source: declared
  description: The Data Catalog API from PopSQL — 7 operation(s) for data catalog.
  name: PopSQL Data Catalog API
  phrasing_intents:
  - id: getConnectionsByConnectionIdCatalog
    intent: Get a connection's data catalog
    question: What tables and columns does a database connection expose?
  - id: patchConnectionsByConnectionIdCatalog
    intent: Update a connection's catalog
    question: How do I refresh the catalog of a connection?
  - id: getConnectionsByConnectionIdCatalogColumns
    intent: Search a connection's columns
    question: Which columns in a connection's tables match a tag?
  - id: getConnectionsByConnectionIdCatalogTables
    intent: Search a connection's tables
    question: What tables exist in a connection's database?
  - id: getConnectionsByConnectionIdDatabasesByDatabaseNameCatalog
    intent: Get a database's catalog
    question: What tables and columns does a specific database expose?
  - id: patchConnectionsByConnectionIdDatabasesByDatabaseNameCatalog
    intent: Update a database's catalog
    question: How do I refresh the catalog of one database?
  - id: getConnectionsByConnectionIdDatabasesByDatabaseNameSchemasBySchemaNameCatalog
    intent: Get a schema's catalog
    question: What tables and columns does a schema expose?
  - id: patchConnectionsByConnectionIdDatabasesByDatabaseNameSchemasBySchemaNameCatalog
    intent: Update a schema's catalog
    question: How do I refresh the catalog of one schema?
  phrasing_ops: 12
  slug: popsql-data-catalog-api
- baseURL: https://api.popsql.com/v1
  baseurl_source: declared
  description: The Query Runs API from PopSQL — 1 operation(s) for query runs.
  name: PopSQL Query Runs API
  phrasing_intents:
  - id: postQueriesByQueryIdRuns
    intent: Run a query
    question: How do I run a saved query in PopSQL?
  phrasing_ops: 1
  slug: popsql-query-runs-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/popsql/capabilities/popsql-capability-edges.yml
  title: PopSQL Business Capability Map
  type: CapabilityMap
  url: capabilities/popsql-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/popsql/agentic-access/popsql-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/popsql-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/popsql/rules/popsql-rules.yml
  title: ''
  type: Spectral
  url: rules/popsql-rules.yml
- group: design
  href: https://artifacts.apis.io/popsql/json-ld/popsql-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/popsql-context.jsonld
- group: design
  href: https://artifacts.apis.io/popsql/vocabulary/popsql-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/popsql-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/popsql/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/popsql/data-model/popsql-data-model.yml
  title: ''
  type: DataModel
  url: data-model/popsql-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://popsql.com/security
- group: design
  href: https://artifacts.apis.io/popsql/conformance/popsql-conformance.yml
  title: ''
  type: Conformance
  url: conformance/popsql-conformance.yml
- group: other
  href: https://artifacts.apis.io/popsql/overlays/popsql-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/popsql-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/popsql/llms/popsql-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/popsql-llms.txt
- group: other
  href: https://artifacts.apis.io/popsql/hosts/popsql-hosts.yml
  title: ''
  type: Hosts
  url: hosts/popsql-hosts.yml
- group: other
  href: https://artifacts.apis.io/popsql/vendors/popsql-vendors.yml
  title: ''
  type: Vendors
  url: vendors/popsql-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://popsql.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://popsql.com/static/press/popsql-presskit-2023.zip
- group: operate
  title: ''
  type: ChangeLog
  url: https://popsql.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/popsql
- group: auth
  href: https://artifacts.apis.io/popsql/authentication/popsql-authentication.yml
  title: ''
  type: Authentication
  url: authentication/popsql-authentication.yml
- group: auth
  href: https://artifacts.apis.io/popsql/security/popsql-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/popsql-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/popsql/security/popsql-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/popsql-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/popsql/security/popsql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/popsql-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://popsql.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.popsql.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.popsql.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.popsql.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.popsql.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://popsql.com/contact
- group: company
  title: ''
  type: Blog
  url: https://popsql.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://popsql.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://popsql.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://popsql.com/privacy
- group: commercial
  href: https://artifacts.apis.io/popsql/terms/popsql-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/popsql-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/popsql/privacy/popsql-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/popsql-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/popsql/compliance/popsql-compliance.yml
  title: ''
  type: Attestations
  url: compliance/popsql-compliance.yml
- group: other
  href: https://artifacts.apis.io/popsql/eligibility/popsql-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/popsql-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/popsql/ai-preferences/popsql-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/popsql-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/popsql/data-license/popsql-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/popsql-data-license.yml
created: '2026-10-29'
description: PopSQL is a unified SQL collaboration workspace that connects everyone in the data analysis process so you can obtain better insights by asking the right questions, together. It offers a collaborative SQL editor, visual query builder, and powerful data sharing tools for teams to work on queries, dashboards, and reports in real time.
image: https://images.ctfassets.net/iv1sg9nibjwl/L9cy5FXJHXiAvZABkKvwa/5308dd58add6c033ac404c556010f445/homepage_og.jpg
json_schemas:
- name: ColumnSearchResult
  property_count: 4
  slug: popsql-column-search-result
- name: TableSearchResult
  property_count: 4
  slug: popsql-table-search-result
- name: UpdateColumnRequest
  property_count: 4
  slug: popsql-update-column-request
- name: UpdateTableRequest
  property_count: 3
  slug: popsql-update-table-request
jsonld:
- class_count: 4
  name: Popsql Context
  property_count: 5
  slug: popsql-context
layout: provider
modified: '2026-10-29'
name: PopSQL
nav: Providers
network: true
overview: 'PopSQL publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Data Catalog API and Query Runs API. Tagged areas include Company, SQL, Collaboration, Data Analytics, and Cloud.


  The PopSQL catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PopSQL''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 30 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: PopSQL API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: popsql-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.7
  coverage:
    artifact_dirs: 33
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 65.9
    developer_ergonomics: 43.5
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/popsql/popsql-2026-11-03T141411.png
security:
- kind: authentication
  name: PopSQL Authentication
  slug: popsql-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PopSQL Domain Security
  slug: popsql-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PopSQL Vulnerability Disclosure
  slug: popsql-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: PopSQL Trust Center
  slug: popsql-trust-center
  summary_line: SOC 2, GDPR
slug: popsql
tags:
- Company
- SQL
- Collaboration
- Data Analytics
- Cloud
website: https://popsql.com/
---
