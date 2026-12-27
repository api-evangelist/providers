---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_server: verified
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
  score: 45.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://geodata.truemetrics.cloud
  baseurl_source: declared
  description: 'A REST endpoint that checks a test recording from a device running the truemetrics SDK against the configuration that device was last served: per-sensor reading counts and rates, upload mode, traffic '
  name: truemetrics Test Result API
  slug: testresult-api
- description: 'A remote Model Context Protocol server giving an AI assistant read-only access to the data the truemetrics dashboard shows: customers, usage, monthly reports, driver-days, devices, stop summaries, SQL'
  name: truemetrics MCP Server
  slug: mcp-server
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/truemetrics/llms/truemetrics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truemetrics-llms.txt
- group: operate
  href: https://artifacts.apis.io/truemetrics/rate-limits/truemetrics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/truemetrics-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/truemetrics/rules/truemetrics-rules.yml
  title: ''
  type: Spectral
  url: rules/truemetrics-rules.yml
- group: design
  href: https://artifacts.apis.io/truemetrics/json-ld/truemetrics-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/truemetrics-context.jsonld
- group: design
  href: https://artifacts.apis.io/truemetrics/vocabulary/truemetrics-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/truemetrics-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/truemetrics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/truemetrics/data-model/truemetrics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/truemetrics-data-model.yml
- group: operate
  href: https://artifacts.apis.io/truemetrics/changelog/truemetrics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/truemetrics-changelog.yml
- group: design
  href: https://artifacts.apis.io/truemetrics/conventions/truemetrics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/truemetrics-conventions.yml
- group: auth
  href: https://artifacts.apis.io/truemetrics/authentication/truemetrics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/truemetrics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/truemetrics/scopes/truemetrics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/truemetrics-scopes.yml
- group: design
  href: https://artifacts.apis.io/truemetrics/lifecycle/truemetrics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/truemetrics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/truemetrics/errors/truemetrics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/truemetrics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/truemetrics/conformance/truemetrics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/truemetrics-conformance.yml
- group: build
  href: https://artifacts.apis.io/truemetrics/mcp/truemetrics-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/truemetrics-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/truemetrics/mcp/truemetrics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/truemetrics-mcp.yml
- group: agent
  href: https://artifacts.apis.io/truemetrics/well-known/truemetrics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/truemetrics-well-known.yml
- group: other
  href: https://artifacts.apis.io/truemetrics/hosts/truemetrics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/truemetrics-hosts.yml
- group: other
  href: https://artifacts.apis.io/truemetrics/vendors/truemetrics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/truemetrics-vendors.yml
- group: build
  href: https://artifacts.apis.io/truemetrics/packages/truemetrics-packages.yml
  title: ''
  type: SDKs
  url: packages/truemetrics-packages.yml
- group: build
  href: https://artifacts.apis.io/truemetrics/packages/truemetrics-packages.yml
  title: ''
  type: Packages
  url: packages/truemetrics-packages.yml
- group: auth
  href: https://artifacts.apis.io/truemetrics/security/truemetrics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truemetrics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.truemetrics.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docu.truemetrics.cloud/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docu.truemetrics.cloud/quickstart
- group: company
  title: ''
  type: Blog
  url: https://blog.truemetrics.io
- group: start
  title: ''
  type: Login
  url: https://dashboard.truemetrics.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.truemetrics.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TRUE-Metrics-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/truemetricsio/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mcp.truemetrics.cloud/mcp
  - status: 403
    url: https://api.truemetrics.cloud/mcp
  - status: 403
    url: https://geodata.truemetrics.cloud/mcp
  - status: 200
    url: https://www.truemetrics.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'truemetrics (Y Combinator backed) learns the last meter of parcel and food deliveries: where couriers really park, which entrance they use and how they walk between the two. An Android SDK records sensor data in the courier app alongside one metadata event per delivery attempt, and truemetrics merges what it sees into a parking place and entrance per address, delivered as a nightly export to S3 or SFTP, an in-app last-meter navigation module, a standalone navigation app, a device test-result REST endpoint, and a read-only remote MCP server over the customer''s dashboard data.'
image: https://cdn.prod.website-files.com/65ba06b45bd9dc58c425042c/65bd0efee2a02a7fa07abac9_og-share.png
json_schemas:
- name: TestResult
  property_count: 11
  slug: truemetrics-test-result
jsonld:
- class_count: 4
  name: Truemetrics Context
  property_count: 12
  slug: truemetrics-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.truemetrics.cloud over streamable HTTP requiring OAuth; 15 tools listed.
  name: truemetrics MCP Server
  slug: truemetrics
modified: '2026-12-24'
name: truemetrics
nav: Providers
network: true
overview: 'truemetrics is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Test Result API, and 1 more. Tagged areas include Company, Logistics, Last Mile Delivery, Geolocation, and Mobile SDK.


  The truemetrics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  truemetrics'' developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, and 25 more developer resources.'
plans:
- name: truemetrics Plans Pricing
  plan_count: 0
  slug: truemetrics-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: truemetrics Rate Limits
  slug: truemetrics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: truemetrics API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: truemetrics-rules
scopes:
- name: truemetrics Scopes
  scope_count: 1
  slug: truemetrics-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 33.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.5
  coverage:
    artifact_dirs: 26
    catalog_earned: 64.2
    catalog_earned_first_party: 8.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 25.3
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 38.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: truemetrics Authentication
  slug: truemetrics-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: truemetrics Domain Security
  slug: truemetrics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: verify-sdk-integration
  slug: truemetrics-verify-sdk-integration
  url: https://artifacts.apis.io/truemetrics/skills/truemetrics-verify-sdk-integration.md
slug: truemetrics
tags:
- Company
- Logistics
- Last Mile Delivery
- Geolocation
- Mobile SDK
- Sensor Data
- Navigation
- MCP
website: https://www.truemetrics.io/
---
