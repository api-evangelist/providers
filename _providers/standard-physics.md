---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 46.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 75
  human_in_the_loop: 10
  name: Standard Physics Agentic Access
  operation_count: 144
  slug: standard-physics-agentic-access
  summary_line: 144 operations · 75 acting · 10 human-in-the-loop
api_count: 4
apis:
- description: The local HTTP control surface started by `openreynolds serve` (default http://127.0.0.1:8787, bearer token) that exposes one machine's own studies - uploads, studies, sessions, messages, approvals, r
  name: OpenReynolds Serve API
  slug: openreynolds-serve-api
- baseURL: https://api.tryreynolds.com
  baseurl_source: declared
  description: The capture API from Standard Physics, for capture.
  name: Standard Physics Capture API
  slug: standard-physics-capture-api
- baseURL: https://app.tryreynolds.com
  baseurl_source: declared
  description: The Cli API from Standard Physics, for cli.
  name: Standard Physics Cli API
  slug: standard-physics-cli-api
- baseURL: https://app.tryreynolds.com
  baseurl_source: declared
  description: The Commands API from Standard Physics, for commands.
  name: Standard Physics Commands API
  slug: standard-physics-commands-api
- baseURL: https://app.tryreynolds.com
  baseurl_source: declared
  description: The Config API from Standard Physics, for config.
  name: Standard Physics Config API
  slug: standard-physics-config-api
- baseURL: https://api.tryreynolds.com
  baseurl_source: declared
  description: The dashboard API from Standard Physics, for dashboard.
  name: Standard Physics Dashboard API
  slug: standard-physics-dashboard-api
- baseURL: https://api.tryreynolds.com
  baseurl_source: declared
  description: The device API from Standard Physics, for device.
  name: Standard Physics Device API
  slug: standard-physics-device-api
- baseURL: https://app.tryreynolds.com
  baseurl_source: declared
  description: The Dl API from Standard Physics, for dl.
  name: Standard Physics Dl API
  slug: standard-physics-dl-api
- baseURL: https://api.tryreynolds.com
  baseurl_source: declared
  description: The exec API from Standard Physics, for exec.
  name: Standard Physics Exec API
  slug: standard-physics-exec-api
- baseURL: https://api.tryreynolds.com
  baseurl_source: declared
  description: The felix API from Standard Physics, for felix.
  name: Standard Physics Felix API
  slug: standard-physics-felix-api
- baseURL: https://api.tryreynolds.com
  baseurl_source: declared
  description: The files API from Standard Physics, for files.
  name: Standard Physics Files API
  slug: standard-physics-files-api
- baseURL: https://app.tryreynolds.com
  baseurl_source: declared
  description: The Healthz API from Standard Physics, for healthz.
  name: Standard Physics Healthz API
  slug: standard-physics-healthz-api
- baseURL: https://api.tryreynolds.com
  baseurl_source: declared
  description: The instances API from Standard Physics, for instances.
  name: Standard Physics Instances API
  slug: standard-physics-instances-api
- baseURL: https://api.tryreynolds.com
  baseurl_source: declared
  description: The jobs API from Standard Physics, for jobs.
  name: Standard Physics Jobs API
  slug: standard-physics-jobs-api
- baseURL: https://api.tryreynolds.com
  baseurl_source: declared
  description: The keys API from Standard Physics, for keys.
  name: Standard Physics Keys API
  slug: standard-physics-keys-api
- baseURL: https://api.tryreynolds.com
  baseurl_source: declared
  description: The llm API from Standard Physics, for llm.
  name: Standard Physics Llm API
  slug: standard-physics-llm-api
- baseURL: https://app.tryreynolds.com
  baseurl_source: declared
  description: The Me API from Standard Physics, for me.
  name: Standard Physics Me API
  slug: standard-physics-me-api
- baseURL: https://api.tryreynolds.com
  baseurl_source: declared
  description: The meta API from Standard Physics, for meta.
  name: Standard Physics Meta API
  slug: standard-physics-meta-api
- baseURL: https://app.tryreynolds.com
  baseurl_source: declared
  description: The Oauth API from Standard Physics, for oauth.
  name: Standard Physics OAuth API
  slug: standard-physics-oauth-api
- baseURL: https://app.tryreynolds.com
  baseurl_source: declared
  description: The Plans API from Standard Physics, for plans.
  name: Standard Physics Plans API
  slug: standard-physics-plans-api
- baseURL: https://app.tryreynolds.com
  baseurl_source: declared
  description: The Providers API from Standard Physics, for providers.
  name: Standard Physics Providers API
  slug: standard-physics-providers-api
- baseURL: https://app.tryreynolds.com
  baseurl_source: declared
  description: The Replay API from Standard Physics, for replay.
  name: Standard Physics Replay API
  slug: standard-physics-replay-api
- baseURL: https://app.tryreynolds.com
  baseurl_source: declared
  description: The Reynolds API from Standard Physics, for reynolds.
  name: Standard Physics Reynolds API
  slug: standard-physics-reynolds-api
- baseURL: https://app.tryreynolds.com
  baseurl_source: declared
  description: The Running API from Standard Physics, for running.
  name: Standard Physics Running API
  slug: standard-physics-running-api
- baseURL: https://app.tryreynolds.com
  baseurl_source: declared
  description: The Session API from Standard Physics, for session.
  name: Standard Physics Session API
  slug: standard-physics-session-api
- baseURL: https://app.tryreynolds.com
  baseurl_source: declared
  description: The Storage API from Standard Physics, for storage.
  name: Standard Physics Storage API
  slug: standard-physics-storage-api
- baseURL: https://app.tryreynolds.com
  baseurl_source: declared
  description: The Studies API from Standard Physics, for studies.
  name: Standard Physics Studies API
  slug: standard-physics-studies-api
- baseURL: https://api.tryreynolds.com
  baseurl_source: declared
  description: The traces API from Standard Physics, for traces.
  name: Standard Physics Traces API
  slug: standard-physics-traces-api
- baseURL: https://api.tryreynolds.com
  baseurl_source: declared
  description: The workspace API from Standard Physics, for workspace.
  name: Standard Physics Workspace API
  slug: standard-physics-workspace-api
- baseURL: https://api.tryreynolds.com
  baseurl_source: declared
  description: The Account API from Standard Physics, for account.
  name: Standard Physics Account API
  slug: standard-physics-account-api
- baseURL: https://api.tryreynolds.com
  baseurl_source: declared
  description: The Billing API from Standard Physics, for billing.
  name: Standard Physics Billing API
  slug: standard-physics-billing-api
- baseURL: https://api.tryreynolds.com
  baseurl_source: declared
  description: The Rewards API from Standard Physics, for rewards.
  name: Standard Physics Rewards API
  slug: standard-physics-rewards-api
artifact_total: 49
common:
- group: agent
  href: https://artifacts.apis.io/standard-physics/agentic-access/standard-physics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/standard-physics-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/standard-physics/rate-limits/standard-physics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/standard-physics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/standard-physics/plans/standard-physics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/standard-physics-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/standard-physics/rules/standard-physics-rules.yml
  title: ''
  type: Spectral
  url: rules/standard-physics-rules.yml
- group: design
  href: https://artifacts.apis.io/standard-physics/json-ld/standard-physics-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/standard-physics-context.jsonld
- group: design
  href: https://artifacts.apis.io/standard-physics/vocabulary/standard-physics-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/standard-physics-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/standard-physics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/standard-physics/data-model/standard-physics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/standard-physics-data-model.yml
- group: build
  href: https://artifacts.apis.io/standard-physics/cli/standard-physics-cli.yml
  title: ''
  type: CLI
  url: cli/standard-physics-cli.yml
- group: operate
  href: https://artifacts.apis.io/standard-physics/changelog/standard-physics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/standard-physics-changelog.yml
- group: design
  href: https://artifacts.apis.io/standard-physics/conventions/standard-physics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/standard-physics-conventions.yml
- group: auth
  href: https://artifacts.apis.io/standard-physics/authentication/standard-physics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/standard-physics-authentication.yml
- group: design
  href: https://artifacts.apis.io/standard-physics/lifecycle/standard-physics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/standard-physics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/standard-physics/errors/standard-physics-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/standard-physics-error-codes.yml
- group: design
  href: https://artifacts.apis.io/standard-physics/errors/standard-physics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/standard-physics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/standard-physics/conformance/standard-physics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/standard-physics-conformance.yml
- group: other
  href: https://artifacts.apis.io/standard-physics/overlays/standard-physics-app-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/standard-physics-app-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/standard-physics/llms/standard-physics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/standard-physics-llms.txt
- group: build
  href: https://artifacts.apis.io/standard-physics/mcp/standard-physics-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/standard-physics-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/standard-physics/mcp/standard-physics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/standard-physics-mcp.yml
- group: agent
  href: https://artifacts.apis.io/standard-physics/well-known/standard-physics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/standard-physics-well-known.yml
- group: other
  href: https://artifacts.apis.io/standard-physics/hosts/standard-physics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/standard-physics-hosts.yml
- group: build
  href: https://artifacts.apis.io/standard-physics/integrations/standard-physics-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/standard-physics-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/standard-physics/vendors/standard-physics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/standard-physics-vendors.yml
- group: build
  href: https://artifacts.apis.io/standard-physics/packages/standard-physics-packages.yml
  title: ''
  type: SDKs
  url: packages/standard-physics-packages.yml
- group: build
  href: https://artifacts.apis.io/standard-physics/packages/standard-physics-packages.yml
  title: ''
  type: Packages
  url: packages/standard-physics-packages.yml
- group: auth
  href: https://artifacts.apis.io/standard-physics/security/standard-physics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/standard-physics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://standardphysics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tryreynolds.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://tryreynolds.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://tryreynolds.com/docs/support
- group: operate
  title: ''
  type: ChangeLog
  url: https://tryreynolds.com/docs/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://tryreynolds.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.tryreynolds.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/InviscidAI
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.tryreynolds.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://standardphysics.com/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://tryreynolds.com/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/standard-physics/
- group: other
  title: ''
  type: X
  url: https://x.com/StandardPhys
created: '2026-12-23'
description: Standard Physics (YC W26) builds AI agents that do engineering physics for anything that moves air, water or heat. Reynolds is an open-source agent (OpenReynolds, MIT, pip install openreynolds) that writes, meshes and runs OpenFOAM CFD cases from a plain-language request, with a CLI, Python SDK, local serve API, MCP mode and webhooks. Archimedes runs Reynolds in a loop to design, simulate and improve candidate designs, and Inviscid AI applies the same engine to live building telemetry.
image: https://standardphysics.com/assets/og.jpg
json_schemas:
- name: CheckoutBody
  property_count: 3
  slug: standard-physics-checkout-body
- name: CreateBody
  property_count: 4
  slug: standard-physics-create-body
- name: CreateInstance
  property_count: 4
  slug: standard-physics-create-instance
- name: CreateStudy
  property_count: 5
  slug: standard-physics-create-study
- name: ExecBody
  property_count: 5
  slug: standard-physics-exec-body
- name: JobBody
  property_count: 5
  slug: standard-physics-job-body
jsonld:
- class_count: 24
  name: Standard Physics Context
  property_count: 47
  slug: standard-physics-context
layout: provider
mcp_servers:
- description: 'Reynolds, the Standard Physics CFD agent, served over MCP: a hosted streamable-HTTP server at https://app.tryreynolds.com/mcp (Bearer rmcp_ token minted on the account page) and a local stdio server s'
  name: Standard Physics Reynolds MCP server
  slug: standard-physics-reynolds-mcp-server
modified: '2026-12-23'
name: Standard Physics
nav: Providers
network: true
overview: 'Standard Physics publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Capture API, Cli API, Commands API, and 29 more. Tagged areas include Company, Computational Fluid Dynamics, Simulation, Engineering, and AI Agents.


  The Standard Physics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Standard Physics'' developer surface includes CLI, changelog, authentication, documentation, getting-started guide, support, pricing, and 33 more developer resources.'
plans:
- name: Standard Physics Plans Pricing
  plan_count: 4
  slug: standard-physics-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 4
  name: Standard Physics Rate Limits
  slug: standard-physics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Standard Physics API Rules
  rule_count: 38
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 5
  slug: standard-physics-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.79
  coverage:
    artifact_dirs: 29
    catalog_earned: 81.2
    catalog_earned_first_party: 24.0
    catalog_gap: 33.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 63.8
    developer_ergonomics: 55.2
    discoverability: 71.7
    operational_transparency: 47.6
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
      callable: 90.3
      derived: 0
      marker_coverage: 90.3
      total: 31
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Standard Physics Authentication
  slug: standard-physics-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Standard Physics Domain Security
  slug: standard-physics-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: felix-gpu-solve
  slug: standard-physics-felix-gpu-solve
  url: https://artifacts.apis.io/standard-physics/skills/standard-physics-felix-gpu-solve.md
- name: run-cfd-study
  slug: standard-physics-run-cfd-study
  url: https://artifacts.apis.io/standard-physics/skills/standard-physics-run-cfd-study.md
- name: workspace-job
  slug: standard-physics-workspace-job
  url: https://artifacts.apis.io/standard-physics/skills/standard-physics-workspace-job.md
slug: standard-physics
tags:
- Company
- Computational Fluid Dynamics
- Simulation
- Engineering
- AI Agents
- OpenFOAM
- Open Source
- Physics
website: https://standardphysics.com/
---
