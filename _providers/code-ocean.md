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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Code Ocean Agentic Access
  operation_count: 26
  slug: code-ocean-agentic-access
  summary_line: 26 operations · 14 acting
api_count: 1
apis:
- baseURL: https://codeocean.com/api/v1
  baseurl_source: declared
  description: Reproducible compute capsules and pipelines
  name: Code Ocean Capsules API
  slug: code-ocean-capsules-api
- baseURL: https://codeocean.com/api/v1
  baseurl_source: declared
  description: Runs of capsules and pipelines
  name: Code Ocean Computations API
  slug: code-ocean-computations-api
- baseURL: https://codeocean.com/api/v1
  baseurl_source: declared
  description: Versioned datasets and result data
  name: Code Ocean Data Assets API
  slug: code-ocean-data-assets-api
artifact_total: 15
collections:
- collection_type: open
  name: Code Ocean Capsules API
  slug: open-code-ocean-capsules-api
- collection_type: open
  name: Code Ocean Capsules Computations API
  slug: open-code-ocean-computations-api
- collection_type: open
  name: Code Ocean Capsules Data Assets API
  slug: open-code-ocean-data-assets-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.codeocean.com/
- group: other
  href: https://artifacts.apis.io/code-ocean/overlays/code-ocean-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/code-ocean-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.codeocean.com/user-guide/code-ocean-api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.codeocean.com/user-guide/code-ocean-api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.codeocean.com/user-guide/code-ocean-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.codeocean.com/user-guide/key-concepts
- group: auth
  href: https://artifacts.apis.io/code-ocean/authentication/code-ocean-authentication.yml
  title: ''
  type: Authentication
  url: authentication/code-ocean-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/codeocean
- group: build
  href: https://artifacts.apis.io/code-ocean/packages/code-ocean-packages.yml
  title: ''
  type: Packages
  url: packages/code-ocean-packages.yml
- group: build
  href: https://artifacts.apis.io/code-ocean/packages/code-ocean-packages.yml
  title: ''
  type: SDKs
  url: packages/code-ocean-packages.yml
- group: agent
  href: https://artifacts.apis.io/code-ocean/mcp/code-ocean-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/code-ocean-mcp.yml
- group: agent
  href: https://artifacts.apis.io/code-ocean/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/code-ocean/scopes/code-ocean-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/code-ocean-scopes.yml
- group: design
  href: https://artifacts.apis.io/code-ocean/errors/code-ocean-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/code-ocean-problem-types.yml
- group: design
  href: https://artifacts.apis.io/code-ocean/conventions/code-ocean-conventions.yml
  title: ''
  type: Conventions
  url: conventions/code-ocean-conventions.yml
- group: design
  href: https://artifacts.apis.io/code-ocean/conformance/code-ocean-conformance.yml
  title: ''
  type: Conformance
  url: conformance/code-ocean-conformance.yml
- group: design
  href: https://artifacts.apis.io/code-ocean/lifecycle/code-ocean-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/code-ocean-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/code-ocean/data-model/code-ocean-data-model.yml
  title: ''
  type: DataModel
  url: data-model/code-ocean-data-model.yml
- group: agent
  href: https://artifacts.apis.io/code-ocean/agentic-access/code-ocean-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/code-ocean-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/code-ocean/security/code-ocean-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/code-ocean-domain-security.yml
created: '2026-07-17'
description: Code Ocean is a computational research platform that helps scientists, engineers, and research organizations produce, manage, and reproduce computational science at scale. Its cloud environment centers on three resources — Capsules and Pipelines (self-contained, versioned compute environments that bundle code, data, environment, and results), Computations (tracked runs of those capsules and pipelines), and Data Assets (versioned datasets and captured results). Code Ocean exposes a REST API, an official Python SDK, and an official Model Context Protocol (MCP) server so teams can automate reproducible research, integrate the platform into data pipelines, and drive capsules and data assets from agents. The company was surfaced as a Battery Ventures portfolio company and is widely used across life sciences, biotech, and academic research computing.
image: https://raw.githubusercontent.com/codeocean/branding/main/logo/CO_logo_135x72.png
layout: provider
mcp_servers:
- description: Official Code Ocean MCP server. Provides tools to search and run capsules and pipelines and to manage data assets. Runs locally as a stdio child process; authenticates with a Code Ocean access token v
  name: Code Ocean MCP Server
  slug: codeocean
modified: '2026-07-18'
name: Code Ocean
nav: Providers
network: true
overview: 'Code Ocean publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Capsules API, Computations API, and Data Assets API. Tagged areas include Company, Reproducible Research, Computational Science, Data Science, and Research Computing.


  The Code Ocean catalog on APIs.io includes 1 Spectral governance ruleset.


  Code Ocean''s developer surface includes documentation, API reference, getting-started guide, authentication, and 16 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Code Ocean API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: code-ocean-rules
scopes:
- name: Code Ocean Scopes
  scope_count: 4
  slug: code-ocean-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 12.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.17
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 64.4
    developer_ergonomics: 57.6
    discoverability: 65.0
    operational_transparency: 4.8
  previous_composite: 37.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/code-ocean/code-ocean-2026-07-25T205905.png
security:
- kind: authentication
  name: Code Ocean Authentication
  slug: code-ocean-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Code Ocean Domain Security
  slug: code-ocean-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Create a data asset and share it
  slug: code-ocean-create-and-share-data-asset
  url: https://artifacts.apis.io/code-ocean/skills/code-ocean-create-and-share-data-asset.md
- name: Find a pipeline, attach data, and run it
  slug: code-ocean-find-and-run-pipeline
  url: https://artifacts.apis.io/code-ocean/skills/code-ocean-find-and-run-pipeline.md
- name: Run a capsule and retrieve its results
  slug: code-ocean-run-capsule-and-get-results
  url: https://artifacts.apis.io/code-ocean/skills/code-ocean-run-capsule-and-get-results.md
slug: code-ocean
tags:
- Company
- Reproducible Research
- Computational Science
- Data Science
- Research Computing
- Life Sciences
- Pipelines
- MLOps
- Cloud Platform
- Developer Tools
website: https://www.codeocean.com/
---
