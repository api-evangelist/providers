---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Laboratory Love Agentic Access
  operation_count: 10
  slug: laboratory-love-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.laboratory.love/api/v1
  baseurl_source: declared
  description: Status of checkouts created through this API.
  name: Laboratory Love Checkouts API
  slug: laboratory-love-checkouts-api
- baseURL: https://www.laboratory.love/api/v1
  baseurl_source: declared
  description: Products being funded for testing.
  name: Laboratory Love Crowdfunding API
  slug: laboratory-love-crowdfunding-api
- baseURL: https://www.laboratory.love/api/v1
  baseurl_source: declared
  description: Analyte definitions.
  name: Laboratory Love Reference API
  slug: laboratory-love-reference-api
- baseURL: https://www.laboratory.love/api/v1
  baseurl_source: declared
  description: Published product-test results.
  name: Laboratory Love Results API
  slug: laboratory-love-results-api
- baseURL: https://www.laboratory.love/api/v1
  baseurl_source: declared
  description: Direct testing packages.
  name: Laboratory Love Testing orders API
  slug: laboratory-love-testing-orders-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/laboratory-love/agentic-access/laboratory-love-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/laboratory-love-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/laboratory-love/rules/laboratory-love-rules.yml
  title: ''
  type: Spectral
  url: rules/laboratory-love-rules.yml
- group: design
  href: https://artifacts.apis.io/laboratory-love/json-ld/laboratory-love-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/laboratory-love-context.jsonld
- group: design
  href: https://artifacts.apis.io/laboratory-love/vocabulary/laboratory-love-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/laboratory-love-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/laboratory-love/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/laboratory-love/data-model/laboratory-love-data-model.yml
  title: ''
  type: DataModel
  url: data-model/laboratory-love-data-model.yml
- group: operate
  href: https://artifacts.apis.io/laboratory-love/changelog/laboratory-love-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/laboratory-love-changelog.yml
- group: design
  href: https://artifacts.apis.io/laboratory-love/conventions/laboratory-love-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/laboratory-love-conventions.yml
- group: design
  href: https://artifacts.apis.io/laboratory-love/conventions/laboratory-love-conventions.yml
  title: ''
  type: Conventions
  url: conventions/laboratory-love-conventions.yml
- group: design
  href: https://artifacts.apis.io/laboratory-love/errors/laboratory-love-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/laboratory-love-problem-types.yml
- group: design
  href: https://artifacts.apis.io/laboratory-love/conformance/laboratory-love-conformance.yml
  title: ''
  type: Conformance
  url: conformance/laboratory-love-conformance.yml
- group: agent
  href: https://artifacts.apis.io/laboratory-love/llms/laboratory-love-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/laboratory-love-llms.txt
- group: agent
  href: https://artifacts.apis.io/laboratory-love/mcp/laboratory-love-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/laboratory-love-mcp.yml
- group: other
  href: https://artifacts.apis.io/laboratory-love/hosts/laboratory-love-hosts.yml
  title: ''
  type: Hosts
  url: hosts/laboratory-love-hosts.yml
- group: other
  href: https://artifacts.apis.io/laboratory-love/vendors/laboratory-love-vendors.yml
  title: ''
  type: Vendors
  url: vendors/laboratory-love-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.laboratory.love/guides/how-to-test-food-for-bpa-and-phthalates
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.laboratory.love/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://www.laboratory.love/developers
- group: auth
  href: https://artifacts.apis.io/laboratory-love/security/laboratory-love-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laboratory-love-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://laboratory.love/
created: '2026-11-15'
description: Laboratory Love operates an independent testing service that analyzes everyday consumer products for plastic‑related chemicals such as phthalates and bisphenols. Founded by Collin Ferry and run by Very Little Gravitas Indeed, LLC in Oakland, CA, the platform crowdsources funding for tests, publishes detailed results openly, and provides a public API for developers to query data without authentication.
image: https://www.laboratory.love/og/default.jpg
json_schemas:
- name: AnalytesResponse
  property_count: 6
  slug: laboratory-love-analytes-response
- name: ApiIndex
  property_count: 11
  slug: laboratory-love-api-index
- name: CheckoutStatus
  property_count: 12
  slug: laboratory-love-checkout-status
- name: ContributionCheckout
  property_count: 10
  slug: laboratory-love-contribution-checkout
- name: TestingCheckoutRequest
  property_count: 2
  slug: laboratory-love-testing-checkout-request
- name: TestingCheckout
  property_count: 11
  slug: laboratory-love-testing-checkout
jsonld:
- class_count: 28
  name: Laboratory Love Context
  property_count: 129
  slug: laboratory-love-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.laboratory.love.
  name: Laboratory Love MCP Server
  slug: laboratory-love-mcp-yml
modified: '2026-11-15'
name: Laboratory Love
nav: Providers
network: true
overview: 'Laboratory Love publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Checkouts API, Crowdfunding API, Reference API, and 2 more. Tagged areas include Consumer, Testing, Chemistry, and Open Data.


  The Laboratory Love catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Laboratory Love''s developer surface includes changelog, documentation, API reference, and 17 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Laboratory Love API Rules
  rule_count: 71
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 4
  slug: laboratory-love-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 13.3
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.73
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 35.6
    contract_quality: 68.7
    developer_ergonomics: 18.0
    discoverability: 66.7
    operational_transparency: 14.3
  previous_composite: 31.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/laboratory-love/laboratory-love-2026-12-08T223800.png
security:
- kind: domain-security
  name: Laboratory Love Domain Security
  slug: laboratory-love-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: laboratory-love-contribute-crowdfunding
  slug: laboratory-love-contribute-crowdfunding
  url: https://artifacts.apis.io/laboratory-love/skills/laboratory-love-contribute-crowdfunding.md
slug: laboratory-love
tags:
- Consumer
- Testing
- Chemistry
- Open Data
website: https://laboratory.love/
---
