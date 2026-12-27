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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://workflowy.com/api/v1
  baseurl_source: declared
  description: Create, read, update, move, complete, and delete outline nodes.
  name: Workflowy Nodes API
  slug: workflowy-nodes-api
- baseURL: https://workflowy.com/api/v1
  baseurl_source: declared
  description: System targets and user-defined shortcuts that point at nodes.
  name: Workflowy Targets API
  slug: workflowy-targets-api
artifact_total: 11
collections:
- collection_type: open
  name: Workflowy Nodes API
  slug: open-workflowy-nodes-api
- collection_type: open
  name: Workflowy Nodes Targets API
  slug: open-workflowy-targets-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.workflowy.com/feed/
- group: other
  href: https://artifacts.apis.io/workflowy/overlays/workflowy-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/workflowy-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://workflowy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://workflowy.com/help/
- group: docs
  title: ''
  type: APIReference
  url: https://workflowy.com/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://workflowy.com/help/get-started/
- group: operate
  title: ''
  type: Support
  url: https://community.workflowy.com
- group: company
  title: ''
  type: Blog
  url: https://blog.workflowy.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/workflowy
- group: commercial
  title: ''
  type: Pricing
  url: https://workflowy.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://workflowy.com/signup/
- group: start
  title: ''
  type: Login
  url: https://workflowy.com/login/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://workflowy.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.workflowy.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://workflowy.com/whats-new/
- group: operate
  href: https://artifacts.apis.io/workflowy/changelog/workflowy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/workflowy-changelog.yml
- group: agent
  href: https://artifacts.apis.io/workflowy/mcp/workflowy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/workflowy-mcp.yml
- group: build
  href: https://artifacts.apis.io/workflowy/cli/workflowy-cli.yml
  title: ''
  type: CLI
  url: cli/workflowy-cli.yml
- group: agent
  href: https://artifacts.apis.io/workflowy/llms/workflowy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workflowy-llms.txt
- group: agent
  href: https://artifacts.apis.io/workflowy/well-known/workflowy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workflowy-well-known.yml
- group: build
  href: https://artifacts.apis.io/workflowy/packages/workflowy-packages.yml
  title: ''
  type: Packages
  url: packages/workflowy-packages.yml
- group: auth
  href: https://artifacts.apis.io/workflowy/authentication/workflowy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workflowy-authentication.yml
- group: design
  href: https://artifacts.apis.io/workflowy/conventions/workflowy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/workflowy-conventions.yml
- group: design
  href: https://artifacts.apis.io/workflowy/errors/workflowy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/workflowy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/workflowy/lifecycle/workflowy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/workflowy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/workflowy/data-model/workflowy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/workflowy-data-model.yml
- group: design
  href: https://artifacts.apis.io/workflowy/conformance/workflowy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workflowy-conformance.yml
- group: auth
  href: https://artifacts.apis.io/workflowy/security/workflowy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workflowy-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/workflowy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/workflowy/privacy/workflowy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workflowy-privacy-policy.yml
created: '2026-07-17'
description: Workflowy is a minimalist infinite outliner for organizing notes, tasks, and ideas in a single infinitely nested, zoomable bullet list, with mirrors, kanban boards, real-time collaboration, an AI writing assistant, and apps for web, iOS, Android, macOS, and Windows. For developers Workflowy ships an official REST API (nodes and targets at workflowy.com/api/v1, API-key bearer auth), an open-source CLI (wf) with an embedded MCP server, a desktop MCP app for connecting AI agents like Claude and Cursor, and a published llms.txt. A Bloomberg Beta portfolio company.
image: https://workflowy.com/media/webflow/open-graph-image.png
layout: provider
mcp_servers:
- description: Workflowy MCP is a desktop app that lets you connect your Workflowy account to external AI agents over the Model Context Protocol. Documented on Workflowy's official help site; releases are distribute
  name: Workflowy MCP
  slug: workflowy-mcp
modified: '2026-10-06'
name: Workflowy
nav: Providers
network: true
overview: 'Workflowy is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Nodes API and Targets API. Tagged areas include Productivity, Notes, Outliner, Task Management, and List.


  The Workflowy catalog on APIs.io includes 1 Spectral governance ruleset.


  Workflowy''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 23 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Workflowy API Rules
  rule_count: 57
  severity_counts:
    error: 52
    hint: 0
    info: 4
    warn: 1
  slug: workflowy-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 17.9
      score: 18.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.44
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 20.7
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 36.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/workflowy/workflowy-2026-08-17T083141.png
security:
- kind: authentication
  name: Workflowy Authentication
  slug: workflowy-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Workflowy Domain Security
  slug: workflowy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Capture notes and tasks to the Workflowy Inbox
  slug: workflowy-capture-to-inbox
  url: https://artifacts.apis.io/workflowy/skills/workflowy-capture-to-inbox.md
- name: Export and rebuild a full Workflowy outline
  slug: workflowy-export-outline
  url: https://artifacts.apis.io/workflowy/skills/workflowy-export-outline.md
- name: Plan and work today's tasks in Workflowy
  slug: workflowy-plan-today
  url: https://artifacts.apis.io/workflowy/skills/workflowy-plan-today.md
slug: workflowy
tags:
- Productivity
- Notes
- Outliner
- Task Management
- List
- Collaboration
- Knowledge Management
- AI Assistant
website: https://workflowy.com/
---
