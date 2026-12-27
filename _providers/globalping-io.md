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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Globalping Agentic Access
  operation_count: 4
  slug: globalping-io-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.globalping.io
  baseurl_source: declared
  description: Inspect the current user's or IP address's rate limits and credits.
  name: Globalping Limits API
  slug: globalping-io-limits-api
- baseURL: https://api.globalping.io
  baseurl_source: declared
  description: Create network measurements and retrieve their results.
  name: Globalping Measurements API
  slug: globalping-io-measurements-api
- baseURL: https://api.globalping.io
  baseurl_source: declared
  description: Discover the probes currently available for measurements.
  name: Globalping Probes API
  slug: globalping-io-probes-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/globalping-io/agentic-access/globalping-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/globalping-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/globalping-io/rules/globalping-io-rules.yml
  title: ''
  type: Spectral
  url: rules/globalping-io-rules.yml
- group: design
  href: https://artifacts.apis.io/globalping-io/json-ld/globalping-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/globalping-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/globalping-io/vocabulary/globalping-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/globalping-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/globalping-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/globalping-io/data-model/globalping-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/globalping-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/globalping-io/cli/globalping-io-cli.yml
  title: ''
  type: CLI
  url: cli/globalping-io-cli.yml
- group: design
  href: https://artifacts.apis.io/globalping-io/errors/globalping-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/globalping-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/globalping-io/conformance/globalping-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/globalping-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/globalping-io/llms/globalping-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/globalping-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/globalping-io/well-known/globalping-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/globalping-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/globalping-io/hosts/globalping-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/globalping-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/globalping-io/vendors/globalping-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/globalping-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/globalping-io/packages/globalping-io-packages.yml
  title: ''
  type: SDKs
  url: packages/globalping-io-packages.yml
- group: build
  href: https://artifacts.apis.io/globalping-io/packages/globalping-io-packages.yml
  title: ''
  type: Packages
  url: packages/globalping-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://globalping.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.globalping.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/globalping
- group: company
  title: ''
  type: Blog
  url: https://blog.globalping.io
- group: docs
  title: ''
  type: APIReference
  url: https://globalping.io/docs/api.globalping.io
- group: auth
  href: https://artifacts.apis.io/globalping-io/scopes/globalping-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/globalping-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/globalping-io/authentication/globalping-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/globalping-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/globalping-io/security/globalping-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/globalping-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://globalping.io/
created: '2026-11-10'
description: Globalping provides a platform for running network diagnostics such as ping, traceroute, DNS resolve, HTTP requests and MTR from a globally distributed network of probes. It offers a free REST API, CLI, and integrations with Slack, Discord, Zapier and other tools for developers and operators to monitor latency, debug routing issues and benchmark CDN or DNS providers. The service is open source and supported by the jsDelivr team and community sponsors.
image: https://globalping.io/assets/3fa6c41c2a1f13dbead7b146ac043b6b7b0fde83/img/og-globalping.png
json_schemas:
- name: MeasurementRequest
  property_count: 7
  slug: globalping-io-measurement-request
jsonld:
- class_count: 39
  name: Globalping Io Context
  property_count: 64
  slug: globalping-io-context
layout: provider
modified: '2026-11-10'
name: Globalping
nav: Providers
network: true
overview: 'Globalping publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Limits API, Measurements API, and Probes API. Tagged areas include Company, Networks, Monitoring, Open Source, and Free.


  The Globalping catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Globalping''s developer surface includes CLI, engineering blog, API reference, authentication, and 20 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Globalping API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 2
  slug: globalping-io-rules
scopes:
- name: Globalping Scopes
  scope_count: 1
  slug: globalping-io-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.42
  coverage:
    artifact_dirs: 26
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 71.7
    developer_ergonomics: 39.0
    discoverability: 83.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/globalping-io/globalping-io-2026-12-08T212524.png
security:
- kind: authentication
  name: Globalping Authentication
  slug: globalping-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Globalping Domain Security
  slug: globalping-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: measurements
  slug: globalping-io-measurements
  url: https://artifacts.apis.io/globalping-io/skills/globalping-io-measurements.md
slug: globalping-io
tags:
- Company
- Networks
- Monitoring
- Open Source
- Free
website: https://globalping.io/
---
