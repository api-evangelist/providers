---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 18.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Constellation Space Agentic Access
  operation_count: 3
  slug: constellation-space-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.constellation.space
  baseurl_source: declared
  description: Run ML link forecasts on live fleet context.
  name: Constellation Space Predictions API
  slug: constellation-space-predictions-api
- baseURL: https://api.constellation.space
  baseurl_source: declared
  description: Ingest ground telemetry metrics aligned to the fleet graph.
  name: Constellation Space Telemetry API
  slug: constellation-space-telemetry-api
- baseURL: https://api.constellation.space
  baseurl_source: declared
  description: Read the fleet graph — nodes, links, health scores, and routing state.
  name: Constellation Space Topology API
  slug: constellation-space-topology-api
artifact_total: 16
collections:
- collection_type: open
  name: ConstellationOS Predictions API
  slug: open-constellation-space-predictions-api
- collection_type: open
  name: ConstellationOS Predictions Telemetry API
  slug: open-constellation-space-telemetry-api
- collection_type: open
  name: ConstellationOS Predictions Topology API
  slug: open-constellation-space-topology-api
common:
- group: other
  href: https://artifacts.apis.io/constellation-space/overlays/constellation-space-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/constellation-space-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/constellation-space/agentic-access/constellation-space-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/constellation-space-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/constellation-space/security/constellation-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/constellation-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://constellation.space
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.constellation.space
- group: docs
  title: ''
  type: Documentation
  url: https://docs.constellation.space
- group: docs
  title: ''
  type: APIReference
  url: https://docs.constellation.space/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.constellation.space/getting-started/quick-start
- group: start
  title: ''
  type: SignUp
  url: https://console.constellation.space/app/
- group: start
  title: ''
  type: Login
  url: https://console.constellation.space/app/
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.constellation.space/getting-started/plans-and-billing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.constellation.space/
- group: operate
  title: ''
  type: Support
  url: mailto:contact@constellation.space
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/constellationspace/
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/constspace
- group: auth
  href: https://artifacts.apis.io/constellation-space/authentication/constellation-space-authentication.yml
  title: ''
  type: Authentication
  url: authentication/constellation-space-authentication.yml
- group: auth
  href: https://artifacts.apis.io/constellation-space/scopes/constellation-space-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/constellation-space-scopes.yml
- group: design
  href: https://artifacts.apis.io/constellation-space/conventions/constellation-space-conventions.yml
  title: ''
  type: Conventions
  url: conventions/constellation-space-conventions.yml
- group: design
  href: https://artifacts.apis.io/constellation-space/lifecycle/constellation-space-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/constellation-space-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/constellation-space/errors/constellation-space-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/constellation-space-problem-types.yml
- group: design
  href: https://artifacts.apis.io/constellation-space/data-model/constellation-space-data-model.yml
  title: ''
  type: DataModel
  url: data-model/constellation-space-data-model.yml
- group: agent
  href: https://artifacts.apis.io/constellation-space/mcp/constellation-space-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/constellation-space-mcp.yml
- group: start
  href: https://artifacts.apis.io/constellation-space/sandbox/constellation-space-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/constellation-space-sandbox.yml
- group: build
  href: https://artifacts.apis.io/constellation-space/cli/constellation-space-cli.yml
  title: ''
  type: CLI
  url: cli/constellation-space-cli.yml
- group: build
  href: https://artifacts.apis.io/constellation-space/packages/constellation-space-packages.yml
  title: ''
  type: Packages
  url: packages/constellation-space-packages.yml
- group: agent
  href: https://artifacts.apis.io/constellation-space/llms/constellation-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/constellation-space-llms.txt
- group: design
  href: https://artifacts.apis.io/constellation-space/conformance/constellation-space-conformance.yml
  title: ''
  type: Conformance
  url: conformance/constellation-space-conformance.yml
- group: agent
  href: https://artifacts.apis.io/constellation-space/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/constellation-space/security/constellation-space-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/constellation-space-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://constellation.space/security
- group: auth
  href: https://artifacts.apis.io/constellation-space/security/constellation-space-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/constellation-space-trust-center.yml
created: '2026-07-17'
description: Constellation Space Corp (ConstellationOS) is the ML-native operations platform for satellite fleets, founded in 2025 in Seattle and backed by Y Combinator. Operators connect ground telemetry through one API and one schema, run machine-learning link forecasts on live fleet context (SNR and link fade, traffic, weather, jamming, and conjunction), and act under operator policy with automated routing, stream isolation, and failover. The ConstellationOS HTTP API exposes fleet topology reads, telemetry ingestion, and predictions, secured with scoped bearer tokens, alongside a web console, a fleet agent CLI, and a public status page.
image: https://constellation.space/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP; 3 tools listed. A candidate, not confirmed as published by the provider.
  name: Constellation Space MCP Server
  slug: constellation-space
modified: '2026-07-18'
name: Constellation Space
nav: Providers
network: true
overview: 'Constellation Space publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Predictions API, Telemetry API, and Topology API. Tagged areas include Company, Satellite, Space, Telemetry, and Machine Learning.


  The Constellation Space catalog on APIs.io includes 1 Spectral governance ruleset.


  Constellation Space''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, support, authentication, and 24 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Constellation Space API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: constellation-space-rules
scopes:
- name: Constellation Space Scopes
  scope_count: 3
  slug: constellation-space-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 15.1
      score: 35.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.74
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 64.4
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/constellation-space/constellation-space-2026-08-17T083213.png
security:
- kind: authentication
  name: Constellation Space Authentication
  slug: constellation-space-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Constellation Space Domain Security
  slug: constellation-space-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Constellation Space Vulnerability Disclosure
  slug: constellation-space-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Constellation Space Trust Center
  slug: constellation-space-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: Ingest ground telemetry
  slug: constellation-space-ingest-telemetry
  url: https://artifacts.apis.io/constellation-space/skills/constellation-space-ingest-telemetry.md
- name: Read fleet topology and run a link forecast
  slug: constellation-space-read-topology-and-predict
  url: https://artifacts.apis.io/constellation-space/skills/constellation-space-read-topology-and-predict.md
slug: constellation-space
tags:
- Company
- Satellite
- Space
- Telemetry
- Machine Learning
- Fleet Operations
- Ground Segment
- Predictions
website: https://constellation.space
---
