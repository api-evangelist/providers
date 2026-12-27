---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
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
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Penguin Statistics Agentic Access
  operation_count: 19
  slug: penguin-stats-io-agentic-access
  summary_line: 19 operations · 5 acting
api_count: 2
apis:
- description: Read-only remote MCP server (Streamable HTTP, no authentication) whose tools find items and stages by name or code in any language, rank where to farm an item, list what a stage drops, list a server's
  name: Penguin Statistics MCP Server
  slug: penguin-statistics-mcp-server
- baseURL: https://penguin-stats.io/
  baseurl_source: declared
  description: The Account API from Penguin Statistics, for account.
  name: Penguin Statistics Account API
  slug: penguin-stats-io-account-api
- baseURL: https://penguin-stats.io/
  baseurl_source: declared
  description: The EventPeriod API from Penguin Statistics, for eventperiod.
  name: Penguin Statistics Event Period API
  slug: penguin-stats-io-eventperiod-api
- baseURL: https://penguin-stats.io/
  baseurl_source: declared
  description: The Formula API from Penguin Statistics, for formula.
  name: Penguin Statistics Formula API
  slug: penguin-stats-io-formula-api
- baseURL: https://penguin-stats.io/
  baseurl_source: declared
  description: The FrontendConfig API from Penguin Statistics, for frontendconfig.
  name: Penguin Statistics Frontend Config API
  slug: penguin-stats-io-frontendconfig-api
- baseURL: https://penguin-stats.io/
  baseurl_source: declared
  description: The Item API from Penguin Statistics, for item.
  name: Penguin Statistics Item API
  slug: penguin-stats-io-item-api
- baseURL: https://penguin-stats.io/
  baseurl_source: declared
  description: The Notice API from Penguin Statistics, for notice.
  name: Penguin Statistics Notice API
  slug: penguin-stats-io-notice-api
- baseURL: https://penguin-stats.io/
  baseurl_source: declared
  description: The Report API from Penguin Statistics, for report.
  name: Penguin Statistics Report API
  slug: penguin-stats-io-report-api
- baseURL: https://penguin-stats.io/
  baseurl_source: declared
  description: The Result API from Penguin Statistics, for result.
  name: Penguin Statistics Result API
  slug: penguin-stats-io-result-api
- baseURL: https://penguin-stats.io/
  baseurl_source: declared
  description: The SiteStats API from Penguin Statistics, for sitestats.
  name: Penguin Statistics Site Stats API
  slug: penguin-stats-io-sitestats-api
- baseURL: https://penguin-stats.io/
  baseurl_source: declared
  description: The Stage API from Penguin Statistics, for stage.
  name: Penguin Statistics Stage API
  slug: penguin-stats-io-stage-api
- baseURL: https://penguin-stats.io/
  baseurl_source: declared
  description: The Zone API from Penguin Statistics, for zone.
  name: Penguin Statistics Zone API
  slug: penguin-stats-io-zone-api
artifact_total: 29
common:
- group: agent
  href: https://artifacts.apis.io/penguin-stats-io/agentic-access/penguin-stats-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/penguin-stats-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/penguin-stats-io/rate-limits/penguin-stats-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/penguin-stats-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/penguin-stats-io/plans/penguin-stats-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/penguin-stats-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/penguin-stats-io/rules/penguin-stats-io-rules.yml
  title: ''
  type: Spectral
  url: rules/penguin-stats-io-rules.yml
- group: design
  href: https://artifacts.apis.io/penguin-stats-io/json-ld/penguin-stats-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/penguin-stats-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/penguin-stats-io/vocabulary/penguin-stats-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/penguin-stats-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/penguin-stats-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/penguin-stats-io/data-model/penguin-stats-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/penguin-stats-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/penguin-stats-io/components/penguin-stats-io-components.yml
  title: ''
  type: Components
  url: components/penguin-stats-io-components.yml
- group: operate
  href: https://artifacts.apis.io/penguin-stats-io/changelog/penguin-stats-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/penguin-stats-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/penguin-stats-io/conventions/penguin-stats-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/penguin-stats-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/penguin-statistics/backend-next/blob/main/SECURITY.md
- group: operate
  title: ''
  type: StatusPage
  url: https://status.penguin-stats.io/
- group: design
  href: https://artifacts.apis.io/penguin-stats-io/lifecycle/penguin-stats-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/penguin-stats-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/penguin-stats-io/errors/penguin-stats-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/penguin-stats-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/penguin-stats-io/conformance/penguin-stats-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/penguin-stats-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/penguin-stats-io/overlays/penguin-stats-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/penguin-stats-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/penguin-stats-io/llms/penguin-stats-io-mcp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/penguin-stats-io-mcp-llms.txt
- group: agent
  href: https://artifacts.apis.io/penguin-stats-io/llms/penguin-stats-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/penguin-stats-io-llms.txt
- group: build
  href: https://artifacts.apis.io/penguin-stats-io/mcp/penguin-stats-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/penguin-stats-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/penguin-stats-io/mcp/penguin-stats-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/penguin-stats-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/penguin-stats-io/well-known/penguin-stats-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/penguin-stats-io-security.txt
- group: agent
  href: https://artifacts.apis.io/penguin-stats-io/well-known/penguin-stats-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/penguin-stats-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/penguin-stats-io/hosts/penguin-stats-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/penguin-stats-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/penguin-stats-io/integrations/penguin-stats-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/penguin-stats-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/penguin-stats-io/vendors/penguin-stats-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/penguin-stats-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/penguin-stats-io/authentication/penguin-stats-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/penguin-stats-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/penguin-stats-io/security/penguin-stats-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/penguin-stats-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/penguin-stats-io/security/penguin-stats-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/penguin-stats-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://penguin-stats.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.penguin-stats.io/home
- group: docs
  title: ''
  type: Documentation
  url: https://developer.penguin-stats.io/public-api
- group: docs
  title: ''
  type: APIReference
  url: https://penguin-stats.io/swagger/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/penguin-statistics
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/penguin-statistics/backend-next
created: '2026-12-25'
description: 'Penguin Statistics (企鹅物流数据统计) is a volunteer-run, crowdsourced statistics project for the game Arknights (明日方舟): players submit the items each stage run drops, and the project publishes per-server drop rates, sanity cost per item, event periods and trends for the CN, US, JP and KR game servers. It offers an anonymous public REST API with a published Swagger contract, an RFC 9727 API catalog, an llms.txt guide, a read-only remote MCP server and a provider-published Agent Skill. Data is licensed CC BY-NC 4.0 and the backend source code is MIT.'
image: https://penguin-stats.io/favicon/android-chrome-512x512.png
json_schemas:
- name: exusiai_dev_backend-next_internal_model_v2.Item
  property_count: 11
  slug: penguin-stats-io-exusiai-dev-backend-next-internal-model-v2-item
- name: exusiai_dev_backend-next_internal_model_v2.SiteStats
  property_count: 4
  slug: penguin-stats-io-exusiai-dev-backend-next-internal-model-v2-site-stats
- name: exusiai_dev_backend-next_internal_model_v2.Stage
  property_count: 11
  slug: penguin-stats-io-exusiai-dev-backend-next-internal-model-v2-stage
- name: exusiai_dev_backend-next_internal_model_v2.Zone
  property_count: 9
  slug: penguin-stats-io-exusiai-dev-backend-next-internal-model-v2-zone
- name: model.Existence
  property_count: 4
  slug: penguin-stats-io-model-existence
- name: types.SingularReportRequest
  property_count: 7
  slug: penguin-stats-io-types-singular-report-request
jsonld:
- class_count: 32
  name: Penguin Stats Io Context
  property_count: 82
  slug: penguin-stats-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.penguin-stats.io over streamable HTTP; 6 tools listed.
  name: Penguin Statistics MCP server
  slug: penguin-statistics-mcp-server
modified: '2026-12-25'
name: Penguin Statistics
nav: Providers
network: true
overview: 'Penguin Statistics publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Event Period API, Formula API, and 9 more. Tagged areas include Company, Gaming, Statistics, Open Data, and Crowdsourcing.


  The Penguin Statistics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Penguin Statistics'' developer surface includes changelog, authentication, documentation, API reference, and 31 more developer resources.'
plans:
- name: Penguin Statistics Plans Pricing
  plan_count: 1
  slug: penguin-stats-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: Penguin Statistics Rate Limits
  slug: penguin-stats-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Penguin Statistics API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 2
  slug: penguin-stats-io-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.7
      facet: regulatory
      mean: 13.3
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.72
  coverage:
    artifact_dirs: 27
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 29.2
    developer_ergonomics: 44.2
    discoverability: 85.0
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 11
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Penguin Statistics Authentication
  slug: penguin-stats-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Penguin Statistics Domain Security
  slug: penguin-stats-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Penguin Statistics Vulnerability Disclosure
  slug: penguin-stats-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: penguin-stats-io-find-where-to-farm
  slug: penguin-stats-io-find-where-to-farm
  url: https://artifacts.apis.io/penguin-stats-io/skills/penguin-stats-io-find-where-to-farm.md
- name: penguin-stats-io-stage-drops
  slug: penguin-stats-io-stage-drops
  url: https://artifacts.apis.io/penguin-stats-io/skills/penguin-stats-io-stage-drops.md
slug: penguin-stats-io
tags:
- Company
- Gaming
- Statistics
- Open Data
- Crowdsourcing
- MCP
- Arknights
website: https://penguin-stats.io/
---
