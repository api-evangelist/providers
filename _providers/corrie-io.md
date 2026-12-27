---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Corrie Agentic Access
  operation_count: 2
  slug: corrie-io-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Free, public, unauthenticated remote MCP server (Streamable HTTP) whose check_website tool grades any public website's HTTPS setup, TLS certificate and security headers with a 0-100 score and plain-En
  name: Corrie Website Check MCP Server
  slug: corrie-website-check-mcp
- description: Single GET endpoint that returns the current settings of one Corrie Config environment as JSON, .env or shell exports, authenticated with a cfg_ environment key, with ETag and 304 support for cheap ch
  name: Corrie Config Pull API
  slug: corrie-config-pull-api
- description: 'Unauthenticated JSON behind each public Corrie status page: overall status, per-site 90-day daily uptime and recent incidents, plus embeddable SVG status and uptime badges.'
  name: Corrie Public Status API
  slug: corrie-public-status-api
- baseURL: https://corrie.io
  baseurl_source: declared
  description: Monitored websites and their checks
  name: Corrie Sites API
  slug: corrie-io-sites-api
artifact_total: 18
asyncapis:
- description: ''
  name: Corrie Io Webhooks Catalog
  slug: corrie-io-webhooks-catalog
common:
- group: operate
  href: https://artifacts.apis.io/corrie-io/rate-limits/corrie-io-config-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corrie-io-config-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/corrie-io/agentic-access/corrie-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/corrie-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/corrie-io/rate-limits/corrie-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corrie-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/corrie-io/plans/corrie-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corrie-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/corrie-io/rules/corrie-io-rules.yml
  title: ''
  type: Spectral
  url: rules/corrie-io-rules.yml
- group: design
  href: https://artifacts.apis.io/corrie-io/json-ld/corrie-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/corrie-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/corrie-io/vocabulary/corrie-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/corrie-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/corrie-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/corrie-io/asyncapi/corrie-io-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/corrie-io-webhooks-catalog.yml
- group: design
  href: https://artifacts.apis.io/corrie-io/data-model/corrie-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/corrie-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/corrie-io/cli/corrie-io-cli.yml
  title: ''
  type: CLI
  url: cli/corrie-io-cli.yml
- group: design
  href: https://artifacts.apis.io/corrie-io/conventions/corrie-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corrie-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/corrie-io/authentication/corrie-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corrie-io-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://corrie.io/status/corrie
- group: design
  href: https://artifacts.apis.io/corrie-io/lifecycle/corrie-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/corrie-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/corrie-io/errors/corrie-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/corrie-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/corrie-io/errors/corrie-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/corrie-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/corrie-io/conformance/corrie-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corrie-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/corrie-io/llms/corrie-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corrie-io-llms.txt
- group: build
  href: https://artifacts.apis.io/corrie-io/mcp/corrie-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/corrie-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/corrie-io/mcp/corrie-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/corrie-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/corrie-io/well-known/corrie-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/corrie-io-security.txt
- group: auth
  href: https://artifacts.apis.io/corrie-io/well-known/corrie-io-config-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/corrie-io-config-security.txt
- group: agent
  href: https://artifacts.apis.io/corrie-io/well-known/corrie-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corrie-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/corrie-io/hosts/corrie-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/corrie-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/corrie-io/integrations/corrie-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/corrie-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/corrie-io/vendors/corrie-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/corrie-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/corrie-io/packages/corrie-io-packages.yml
  title: ''
  type: SDKs
  url: packages/corrie-io-packages.yml
- group: build
  href: https://artifacts.apis.io/corrie-io/packages/corrie-io-packages.yml
  title: ''
  type: Packages
  url: packages/corrie-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://corrie.io/security
- group: auth
  href: https://artifacts.apis.io/corrie-io/security/corrie-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/corrie-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/corrie-io/security/corrie-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corrie-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corrie.io/
- group: docs
  title: ''
  type: Documentation
  url: https://corrie.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://corrie.io/resources/api
- group: start
  title: ''
  type: GettingStarted
  url: https://corrie.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://corrie.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://corrie.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://corrie.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corrie.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corrie.io/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@corrie.io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://corrie.io/privacy
created: '2026-12-24'
description: 'Corrie is a website monitoring service for small teams: uptime, keyword, TCP port, DNS record and slow-response checks confirmed from two regions, cron heartbeats, public status pages and badges, and alerts by email, Slack, Discord, Microsoft Teams, PagerDuty, Opsgenie or webhook. It publishes a read-only bearer-token Monitoring API described in OpenAPI, a free public MCP server (Corrie Website Check) that grades any website''s HTTPS and security headers, and Corrie Config, a hosted settings service whose Pull API serves environment settings to apps at start-up.'
image: https://corrie.io/static/brand/corrie-favicon.svg
json_schemas:
- name: Check
  property_count: 5
  slug: corrie-io-check
- name: Site
  property_count: 26
  slug: corrie-io-site
jsonld:
- class_count: 3
  name: Corrie Io Context
  property_count: 31
  slug: corrie-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at corrie.io over streamable HTTP; 1 tool listed.
  name: Corrie Website Check MCP server
  slug: corrie
modified: '2026-12-24'
name: Corrie
nav: Providers
network: true
overview: 'Corrie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Sites API, and 3 more. Tagged areas include Company, Website Monitoring, Uptime, Status Pages, and MCP.


  The Corrie catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Corrie''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Corrie Plans Pricing
  plan_count: 3
  slug: corrie-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: Corrie Config Rate Limits
  slug: corrie-io-config-rate-limits
- limit_count: 6
  name: Corrie Rate Limits
  slug: corrie-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Corrie API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: corrie-io-rules
score:
  band: exemplar
  composite: 67.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    base: 63.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.01
  coverage:
    artifact_dirs: 27
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 79.2
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Corrie Authentication
  slug: corrie-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Corrie Domain Security
  slug: corrie-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Corrie Vulnerability Disclosure
  slug: corrie-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: check-site-uptime
  slug: corrie-io-check-site-uptime
  url: https://artifacts.apis.io/corrie-io/skills/corrie-io-check-site-uptime.md
slug: corrie-io
tags:
- Company
- Website Monitoring
- Uptime
- Status Pages
- MCP
- Configuration Management
- Security Headers
- DevOps
website: https://corrie.io/
---
