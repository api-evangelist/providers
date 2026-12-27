---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Featury provides a REST API documented at https://featury.app/en/docs/api
  name: Featury API
  slug: featury-api
- baseURL: https://api.featury.app
  baseurl_source: declared
  description: 'featury API as documented publicly: 13 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: featury API
  slug: featury-app-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/featury-app/plans/featury-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/featury-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/featury-app/rules/featury-app-rules.yml
  title: ''
  type: Spectral
  url: rules/featury-app-rules.yml
- group: design
  href: https://artifacts.apis.io/featury-app/json-ld/featury-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/featury-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/featury-app/vocabulary/featury-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/featury-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/featury-app/data-model/featury-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/featury-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/featury-app/changelog/featury-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/featury-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/featury-app/conformance/featury-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/featury-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/featury-app/llms/featury-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/featury-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/featury-app/mcp/featury-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/featury-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/featury-app/well-known/featury-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/featury-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/featury-app/hosts/featury-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/featury-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/featury-app/vendors/featury-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/featury-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.featury.app/articles/terms-and-privacy-notice-when-creating-an-account
- group: operate
  title: ''
  type: Support
  url: https://support.featury.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://featury.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://featury.app/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://featury.app/docs/mcp
- group: operate
  title: ''
  type: ChangeLog
  url: https://featury.app/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://support.featury.app/articles/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.featury.app</code
- group: auth
  href: https://artifacts.apis.io/featury-app/security/featury-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/featury-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://featury.app/
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts were found despite accessible documentation.
  evidence:
  - status: 404
    url: https://api.featury.app/openapi.json
  - status: 401
    url: https://api.featury.app/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Featury provides an automated changelog generation tool that reads your team's pull requests and creates a clear, public changelog with RSS. It offers a free tier to start, no credit card required, and supports multiple languages (English, Portuguese, Spanish). The service is hosted at featury.app and includes pricing, features, and a quick start guide.
image: https://featury.app/og/home.png
json_schemas:
- name: GetV1RequestsResponse
  property_count: 1
  slug: featury-app-get-v1-requests-response
- name: PatchV1RequestsIdRequest
  property_count: 6
  slug: featury-app-patch-v1-requests-id-request
- name: PostV1AskRequest
  property_count: 4
  slug: featury-app-post-v1-ask-request
- name: PostV1ChangesRequest
  property_count: 4
  slug: featury-app-post-v1-changes-request
- name: PostV1RequestsIdStatusRequest
  property_count: 3
  slug: featury-app-post-v1-requests-id-status-request
- name: PostV1RequestsRequest
  property_count: 6
  slug: featury-app-post-v1-requests-request
jsonld:
- class_count: 18
  name: Featury App Context
  property_count: 16
  slug: featury-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at support.featury.app.
  name: featury MCP Server
  slug: featury-app-mcp-yml
modified: '2026-11-07'
name: featury
nav: Providers
network: true
overview: 'featury is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Changelog, Automation, Developer Tools, and Open Source.


  The featury catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  featury''s developer surface includes changelog, support, pricing, documentation, getting-started guide, and 17 more developer resources.'
plans:
- name: featury Plans Pricing
  plan_count: 3
  slug: featury-app-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: featury API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: featury-app-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 36.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.83
  coverage:
    artifact_dirs: 18
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 30.2
    discoverability: 66.7
    operational_transparency: 14.3
  previous_composite: 36.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: featury Domain Security
  slug: featury-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: featury-app
tags:
- Company
- Changelog
- Automation
- Developer Tools
- Open Source
website: https://featury.app/
---
