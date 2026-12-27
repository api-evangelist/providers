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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Atla Agentic Access
  operation_count: 7
  slug: atla-agentic-access
  summary_line: 7 operations
api_count: 2
apis:
- baseURL: https://app.atla-ai.com
  baseurl_source: declared
  description: The SDK API from Atla, for sdk.
  name: Atla SDK API
  slug: atla-sdk-api
artifact_total: 10
collections:
- collection_type: open
  name: Atla Insights SDK API
  slug: open-atla-sdk-api
common:
- group: build
  href: https://artifacts.apis.io/atla/mcp/atla-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/atla-tool-crosswalk.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.atla-ai.com/overview
- group: auth
  title: ''
  type: Compliance
  url: https://docs.atla-ai.com/security/trust
- group: agent
  href: https://artifacts.apis.io/atla/llms/atla-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atla-llms.txt
- group: build
  href: https://artifacts.apis.io/atla/packages/atla-packages.yml
  title: ''
  type: SDKs
  url: packages/atla-packages.yml
- group: build
  href: https://artifacts.apis.io/atla/packages/atla-packages.yml
  title: ''
  type: Packages
  url: packages/atla-packages.yml
- group: auth
  href: https://artifacts.apis.io/atla/security/atla-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/atla-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/atla/agentic-access/atla-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/atla-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/atla/rules/atla-rules.yml
  title: ''
  type: Spectral
  url: rules/atla-rules.yml
- group: design
  href: https://artifacts.apis.io/atla/vocabulary/atla-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/atla-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/atla/lifecycle/atla-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/atla-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/atla/a2a/atla-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/atla-a2a.yml
- group: other
  href: https://artifacts.apis.io/atla/hosts/atla-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atla-hosts.yml
- group: build
  href: https://artifacts.apis.io/atla/integrations/atla-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/atla-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/atla/vendors/atla-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atla-vendors.yml
- group: other
  href: https://artifacts.apis.io/atla/overlays/atla-insights-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/atla-insights-overlay.yaml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.atla-ai.com/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.atla-ai.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.atla-ai.com/troubleshooting-faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atla-ai
- group: auth
  href: https://artifacts.apis.io/atla/authentication/atla-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atla-authentication.yml
- group: auth
  href: https://artifacts.apis.io/atla/security/atla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atla-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/atla/mcp/atla-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/atla-mcp.yml
- group: agent
  href: https://artifacts.apis.io/atla/well-known/atla-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atla-well-known.yml
- group: design
  href: https://artifacts.apis.io/atla/conformance/atla-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atla-conformance.yml
- group: design
  href: https://artifacts.apis.io/atla/errors/atla-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/atla-problem-types.yml
- group: design
  href: https://artifacts.apis.io/atla/lifecycle/atla-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/atla-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/atla/conventions/atla-conventions.yml
  title: ''
  type: Conventions
  url: conventions/atla-conventions.yml
- group: design
  href: https://artifacts.apis.io/atla/data-model/atla-data-model.yml
  title: ''
  type: DataModel
  url: data-model/atla-data-model.yml
- group: agent
  href: https://artifacts.apis.io/atla/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://docs.atla-ai.com
created: '2026-07-17'
description: 'Atla builds frontier AI evaluation models (Selene) and Atla Insights, an observability platform for monitoring and improving AI agents. Its Insights Data API exposes OpenTelemetry-based traces and spans of instrumented agent runs — list with time-window and metadata filters, fetch multiple by ID, and retrieve a single trace with full spans, summaries, and custom metrics. Atla ships official Python and JavaScript SDKs and an MCP server. The company is UK-based and backed by Creandum. Note: the Atla Insights platform is scheduled to sunset on 16 February 2026, and the separate Selene evaluation API SDK and MCP server were archived in 2025.'
image: https://avatars.githubusercontent.com/atla-ai
layout: provider
mcp_servers:
- description: Official MCP server providing a standardized interface for LLMs to interact with the Atla API (Selene evaluation). Repository archived by the provider.
  name: Atla MCP Server
  slug: atla-mcp-server
modified: '2026-07-18'
name: Atla
nav: Providers
network: true
overview: 'Atla publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: SDK API. Tagged areas include Company, Software-as-a-Service, Artificial Intelligence, LLM Evaluation, and AI Agents.


  The Atla catalog on APIs.io includes 1 Spectral governance ruleset.


  Atla''s developer surface includes documentation, API reference, getting-started guide, support, authentication, and 26 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Atla API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: atla-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 15.1
      score: 15.1
      weight: 0.15
    base: 41.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.5
  coverage:
    artifact_dirs: 30
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 35.6
    contract_quality: 61.5
    developer_ergonomics: 52.9
    discoverability: 71.7
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 41.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/atla/atla-2026-07-25T201538.png
security:
- kind: authentication
  name: Atla Authentication
  slug: atla-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Atla Domain Security
  slug: atla-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Atla Trust Center
  slug: atla-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: fetch-and-inspect-atla-insights-traces
  slug: atla-fetch-traces
  url: https://artifacts.apis.io/atla/skills/atla-fetch-traces.md
- name: trace
  slug: atla-trace
  url: https://artifacts.apis.io/atla/skills/atla-trace.md
slug: atla
tags:
- Company
- Software-as-a-Service
- Artificial Intelligence
- LLM Evaluation
- AI Agents
- Observability
- Monitoring
- OpenTelemetry
website: https://docs.atla-ai.com
---
