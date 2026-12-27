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
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Flitch Agentic Access
  operation_count: 16
  slug: flitch-io-agentic-access
  summary_line: 16 operations · 3 acting
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP, OAuth) that lets AI assistants such as Claude, ChatGPT, Gemini and Grok build, edit and publish Flitch dashboards, reports and apps. Anonymous tools/list is refused
  name: Flitch MCP Server
  slug: flitch-mcp-server
- baseURL: https://app.flitch.io/api/v1
  baseurl_source: declared
  description: The Audit API from Flitch, for audit.
  name: Flitch Audit API
  slug: flitch-io-audit-api
- baseURL: https://app.flitch.io/api/v1
  baseurl_source: declared
  description: The Calculations API from Flitch, for calculations.
  name: Flitch Calculations API
  slug: flitch-io-calculations-api
- baseURL: https://app.flitch.io/api/v1
  baseurl_source: declared
  description: The Changes API from Flitch, for changes.
  name: Flitch Changes API
  slug: flitch-io-changes-api
- baseURL: https://app.flitch.io/api/v1
  baseurl_source: declared
  description: The Connections API from Flitch, for connections.
  name: Flitch Connections API
  slug: flitch-io-connections-api
- baseURL: https://app.flitch.io/api/v1
  baseurl_source: declared
  description: The Dashboards API from Flitch, for dashboards.
  name: Flitch Dashboards API
  slug: flitch-io-dashboards-api
- baseURL: https://app.flitch.io/api/v1
  baseurl_source: declared
  description: The Datasets API from Flitch, for datasets.
  name: Flitch Datasets API
  slug: flitch-io-datasets-api
- baseURL: https://app.flitch.io/api/v1
  baseurl_source: declared
  description: The Me API from Flitch, for me.
  name: Flitch Me API
  slug: flitch-io-me-api
- baseURL: https://app.flitch.io/api/v1
  baseurl_source: declared
  description: The Space API from Flitch, for space.
  name: Flitch Space API
  slug: flitch-io-space-api
- baseURL: https://app.flitch.io/api/v1
  baseurl_source: declared
  description: The Tables API from Flitch, for tables.
  name: Flitch Tables API
  slug: flitch-io-tables-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/flitch-io/agentic-access/flitch-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flitch-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/flitch-io/rate-limits/flitch-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flitch-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flitch-io/plans/flitch-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flitch-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flitch-io/rules/flitch-io-rules.yml
  title: ''
  type: Spectral
  url: rules/flitch-io-rules.yml
- group: design
  href: https://artifacts.apis.io/flitch-io/json-ld/flitch-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flitch-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/flitch-io/vocabulary/flitch-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flitch-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/flitch-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flitch-io/data-model/flitch-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flitch-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/flitch-io/conventions/flitch-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/flitch-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/flitch-io/conventions/flitch-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flitch-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://flitch.io/security
- group: auth
  href: https://artifacts.apis.io/flitch-io/authentication/flitch-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flitch-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flitch-io/scopes/flitch-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flitch-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/flitch-io/lifecycle/flitch-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/flitch-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flitch-io/lifecycle/flitch-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flitch-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flitch-io/errors/flitch-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flitch-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flitch-io/conformance/flitch-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flitch-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/flitch-io/overlays/flitch-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/flitch-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/flitch-io/llms/flitch-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flitch-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/flitch-io/mcp/flitch-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flitch-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/flitch-io/well-known/flitch-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flitch-io-security.txt
- group: auth
  href: https://artifacts.apis.io/flitch-io/well-known/flitch-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flitch-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/flitch-io/well-known/flitch-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flitch-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/flitch-io/hosts/flitch-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flitch-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/flitch-io/integrations/flitch-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/flitch-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/flitch-io/vendors/flitch-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/flitch-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://flitch.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flitch.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.flitch.io/api
- group: commercial
  title: ''
  type: Pricing
  url: https://flitch.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.flitch.io/
- group: operate
  title: ''
  type: Support
  url: https://flitch.io/contact
- group: auth
  title: ''
  type: Security
  url: https://flitch.io/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flitch.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flitch.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flitch-io/
- group: auth
  href: https://artifacts.apis.io/flitch-io/security/flitch-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flitch-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flitch-io/security/flitch-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flitch-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flitch-io/security/flitch-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flitch-io-domain-security.yml
created: '2026-12-25'
description: Flitch is an AI business intelligence platform and app builder operated by Flitch Solutions Pty Ltd of Perth, Australia. It connects to databases, warehouses and SaaS sources, holds metric definitions, and uses AI to build dashboards, apps, reports and workflows on that data. Flitch exposes a remote MCP server for AI assistants such as Claude and ChatGPT, and a versioned HTTPS/JSON REST API for reading space data and writing rows to input tables.
image: https://flitch.io/og/en.png
jsonld:
- class_count: 2
  name: Flitch Io Context
  property_count: 7
  slug: flitch-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.flitch.io requiring OAuth.
  name: Flitch MCP Server
  slug: flitch
modified: '2026-12-25'
name: Flitch
nav: Providers
network: true
overview: 'Flitch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Audit API, Calculations API, Changes API, and 7 more. Tagged areas include Company, Business Intelligence, Dashboards, Analytics, and Artificial Intelligence.


  The Flitch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flitch''s developer surface includes authentication, documentation, API reference, pricing, support, and 34 more developer resources.'
plans:
- name: Flitch Plans Pricing
  plan_count: 4
  slug: flitch-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: Flitch Rate Limits
  slug: flitch-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Flitch API Rules
  rule_count: 51
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 4
  slug: flitch-io-rules
scopes:
- name: Flitch Scopes
  scope_count: 6
  slug: flitch-io-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 60.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.3
      facet: regulatory
      mean: 15.1
      score: 43.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.56
  coverage:
    artifact_dirs: 26
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 66.2
    developer_ergonomics: 34.3
    discoverability: 85.0
    operational_transparency: 45.2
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
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Flitch Authentication
  slug: flitch-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Flitch Domain Security
  slug: flitch-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Flitch Vulnerability Disclosure
  slug: flitch-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Flitch Trust Center
  slug: flitch-io-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
skill_count: 4
skills:
- name: export-audit-log
  slug: flitch-io-export-audit-log
  url: https://artifacts.apis.io/flitch-io/skills/flitch-io-export-audit-log.md
- name: read-metrics
  slug: flitch-io-read-metrics
  url: https://artifacts.apis.io/flitch-io/skills/flitch-io-read-metrics.md
- name: sync-dataset-rows
  slug: flitch-io-sync-dataset-rows
  url: https://artifacts.apis.io/flitch-io/skills/flitch-io-sync-dataset-rows.md
- name: write-input-table-rows
  slug: flitch-io-write-input-table-rows
  url: https://artifacts.apis.io/flitch-io/skills/flitch-io-write-input-table-rows.md
slug: flitch-io
tags:
- Company
- Business Intelligence
- Dashboards
- Analytics
- Artificial Intelligence
- App Builder
- Workflows
- MCP
- Data Integration
website: https://flitch.io/
---
