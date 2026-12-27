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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL_template: https://{host}
  baseurl_source: spec_template
  description: REST API of the self-hosted PhoenixmlDb server (Server Mode) for containers, documents, indexes, XQuery query execution/compilation/validation, schema registration and stylesheet validation, authentic
  name: PhoenixmlDb API
  slug: phoenixml-dev-api
artifact_total: 16
common:
- group: operate
  href: https://artifacts.apis.io/phoenixml-dev/rate-limits/phoenixml-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/phoenixml-dev-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/phoenixml-dev/rules/phoenixml-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/phoenixml-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/phoenixml-dev/json-ld/phoenixml-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/phoenixml-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/phoenixml-dev/vocabulary/phoenixml-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/phoenixml-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/phoenixml-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/phoenixml-dev/data-model/phoenixml-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/phoenixml-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/phoenixml-dev/cli/phoenixml-dev-cli.yml
  title: ''
  type: CLI
  url: cli/phoenixml-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/phoenixml-dev/changelog/phoenixml-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/phoenixml-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/phoenixml-dev/conventions/phoenixml-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/phoenixml-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/phoenixml-dev/authentication/phoenixml-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/phoenixml-dev-authentication.yml
- group: operate
  href: https://artifacts.apis.io/phoenixml-dev/lifecycle/phoenixml-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/phoenixml-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/phoenixml-dev/lifecycle/phoenixml-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/phoenixml-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/phoenixml-dev/errors/phoenixml-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/phoenixml-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/phoenixml-dev/conformance/phoenixml-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/phoenixml-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/phoenixml-dev/overlays/phoenixml-dev-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/phoenixml-dev-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/phoenixml-dev/llms/phoenixml-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phoenixml-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/phoenixml-dev/mcp/phoenixml-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/phoenixml-dev-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/phoenixml-dev/hosts/phoenixml-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/phoenixml-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/phoenixml-dev/vendors/phoenixml-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/phoenixml-dev-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://phoenixml.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://phoenixml.dev/phoenixmldb/api-reference/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://phoenixml.dev/getting-started/quick-start
- group: operate
  title: ''
  type: ChangeLog
  url: https://phoenixml.dev/release-notes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/phoenixmldb
- group: agent
  title: ''
  type: MCPServer
  url: https://phoenixml.dev/tools/xquery-mcp
- group: auth
  href: https://artifacts.apis.io/phoenixml-dev/security/phoenixml-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phoenixml-dev-domain-security.yml
created: '2026-12-24'
description: PhoenixmlDb (phoenixml.dev) is a modern XML/JSON document database for .NET with XQuery 4.0 and XSLT 3.0/4.0 engines, running in embedded, server or cluster mode with indexing, full-text search and transactions. It also publishes developer tools including xquery and xslt CLIs and the XQuery MCP Server, a local stdio MCP server (dotnet tool xquery-mcp) that gives AI agents XQuery spec reference lookups and lets them validate and execute queries with the PhoenixmlDb XQuery engine.
image: https://phoenixml.dev/img/social-card.png
json_schemas:
- name: PostApiContainersContaineridIndexesRebuildResponse
  property_count: 2
  slug: phoenixml-dev-post-api-containers-containerid-indexes-rebuild-response
- name: PostApiQueryCompileRequest
  property_count: 1
  slug: phoenixml-dev-post-api-query-compile-request
- name: PostApiQueryRequest
  property_count: 2
  slug: phoenixml-dev-post-api-query-request
- name: PostApiQueryValidateRequest
  property_count: 1
  slug: phoenixml-dev-post-api-query-validate-request
- name: PostApiTransformStylesheetsValidateRequest
  property_count: 1
  slug: phoenixml-dev-post-api-transform-stylesheets-validate-request
jsonld:
- class_count: 5
  name: Phoenixml Dev Context
  property_count: 5
  slug: phoenixml-dev-context
layout: provider
mcp_servers:
- description: ''
  name: PhoenixmlDb MCP Server
  slug: xquery-mcp
modified: '2026-12-24'
name: PhoenixmlDb
nav: Providers
network: true
overview: 'PhoenixmlDb is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, XML, XQuery, XSLT, and Database.


  The PhoenixmlDb catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PhoenixmlDb''s developer surface includes CLI, changelog, authentication, API reference, getting-started guide, and 21 more developer resources.'
plans:
- name: PhoenixmlDb Plans Pricing
  plan_count: 0
  slug: phoenixml-dev-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 4
  name: PhoenixmlDb Rate Limits
  slug: phoenixml-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: PhoenixmlDb API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: phoenixml-dev-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 30.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.21
  coverage:
    artifact_dirs: 27
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 25.7
    developer_ergonomics: 41.3
    discoverability: 63.3
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PhoenixmlDb Authentication
  slug: phoenixml-dev-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: PhoenixmlDb Domain Security
  slug: phoenixml-dev-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: manage-container-indexes
  slug: phoenixml-dev-manage-container-indexes
  url: https://artifacts.apis.io/phoenixml-dev/skills/phoenixml-dev-manage-container-indexes.md
- name: register-and-activate-a-schema
  slug: phoenixml-dev-register-and-activate-a-schema
  url: https://artifacts.apis.io/phoenixml-dev/skills/phoenixml-dev-register-and-activate-a-schema.md
- name: validate-and-run-a-query
  slug: phoenixml-dev-validate-and-run-a-query
  url: https://artifacts.apis.io/phoenixml-dev/skills/phoenixml-dev-validate-and-run-a-query.md
slug: phoenixml-dev
tags:
- Company
- XML
- XQuery
- XSLT
- Database
- .NET
- MCP
- Document Database
website: https://phoenixml.dev/
---
