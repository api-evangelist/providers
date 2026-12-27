---
access_model:
  confidence: medium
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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 150
  human_in_the_loop: 4
  name: Stable Baseline Agentic Access
  operation_count: 233
  slug: stablebaseline-io-agentic-access
  summary_line: 233 operations · 150 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: 'Organisation agents: list the agents you may use, ask one a question, hand one a piece of work, follow its job, and approve or decline the changes it proposes.'
  name: Stable Baseline Agents API
  slug: stablebaseline-io-agents-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: Subscriptions, credit packages, payment methods (preview-then-apply).
  name: Stable Baseline Billing API
  slug: stablebaseline-io-billing-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: 'Blueprints: save a project as a blueprint in your organisation''s private library, find and read blueprints, install one as a new project or folder (with a dry run that makes nothing), and follow or un'
  name: Stable Baseline Blueprints API
  slug: stablebaseline-io-blueprints-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: CSV / JSON / TSV uploads for Vega/Vega-Lite charts.
  name: Stable Baseline Data API
  slug: stablebaseline-io-data-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: 'Databases: tables of rows with typed fields and saved views. Ask structured questions (filters, sorting, summaries, paging), read and write rows, import CSV and Excel, and change structure.'
  name: Stable Baseline Databases API
  slug: stablebaseline-io-databases-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: 40+ diagram types (Mermaid, BPMN, D2, PlantUML, GraphViz and more), plus infographics.
  name: Stable Baseline Diagrams API
  slug: stablebaseline-io-diagrams-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: Document CRUD, line-based editing, find-and-replace, version history.
  name: Stable Baseline Documents API
  slug: stablebaseline-io-documents-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: Folder CRUD and reparenting.
  name: Stable Baseline Folders API
  slug: stablebaseline-io-folders-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: Image upload sessions and inline document placement.
  name: Stable Baseline Images API
  slug: stablebaseline-io-images-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: 'Improvements register: features, bugs, risks, evidence, activity.'
  name: Stable Baseline Improvements API
  slug: stablebaseline-io-improvements-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: Knowledge Graph scope, ingest, batch control with credit-cost preview.
  name: Stable Baseline Kg Admin API
  slug: stablebaseline-io-kg-admin-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: Search and retrieval over the company brain (Knowledge Graph).
  name: Stable Baseline Knowledge Graph API
  slug: stablebaseline-io-knowledge-graph-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: Members, invitations, role/profile management, workspace memberships.
  name: Stable Baseline Members API
  slug: stablebaseline-io-members-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: Discover organisations, workspaces, projects, folders, and documents.
  name: Stable Baseline Navigation API
  slug: stablebaseline-io-navigation-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: Organisation, workspace, project lifecycle.
  name: Stable Baseline Organization API
  slug: stablebaseline-io-organization-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: Per-resource permission CRUD with 3-state inheritance overrides.
  name: Stable Baseline Permissions API
  slug: stablebaseline-io-permissions-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: Plans, phases, tasks, dependencies, dependency-cascade preview/apply.
  name: Stable Baseline Plans API
  slug: stablebaseline-io-plans-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: Org settings, feature flags, user preferences, plan entitlements.
  name: Stable Baseline Settings API
  slug: stablebaseline-io-settings-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: 'Anonymous-callable: device-code signup flow entry points.'
  name: Stable Baseline Signup API
  slug: stablebaseline-io-signup-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: Team CRUD and per-workspace access grants.
  name: Stable Baseline Teams API
  slug: stablebaseline-io-teams-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: 'Whiteboards: freeform boards of shapes, sticky notes, stencils, icons, images, tables, charts and frames; AI design of boards, decks and illustrations; the meeting scribe; boards rendered as images.'
  name: Stable Baseline Whiteboards API
  slug: stablebaseline-io-whiteboards-api
- baseURL: https://api.stablebaseline.io/functions/v1/cloud-serve/api/v1
  baseurl_source: declared
  description: 'Workflows: named steps that run the same way every time. List and read them and their runs, save a draft for a person to review and turn on, and start a run of one that is on.'
  name: Stable Baseline Workflows API
  slug: stablebaseline-io-workflows-api
artifact_total: 33
common:
- group: other
  href: https://artifacts.apis.io/stablebaseline-io/capabilities/stablebaseline-io-capability-edges.yml
  title: Stable Baseline Business Capability Map
  type: CapabilityMap
  url: capabilities/stablebaseline-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stablebaseline-io/agentic-access/stablebaseline-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stablebaseline-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/stablebaseline-io/plans/stablebaseline-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stablebaseline-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stablebaseline-io/rules/stablebaseline-io-rules.yml
  title: ''
  type: Spectral
  url: rules/stablebaseline-io-rules.yml
- group: design
  href: https://artifacts.apis.io/stablebaseline-io/json-ld/stablebaseline-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stablebaseline-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/stablebaseline-io/vocabulary/stablebaseline-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stablebaseline-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stablebaseline-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stablebaseline-io/data-model/stablebaseline-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stablebaseline-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/stablebaseline-io/cli/stablebaseline-io-cli.yml
  title: ''
  type: CLI
  url: cli/stablebaseline-io-cli.yml
- group: design
  href: https://artifacts.apis.io/stablebaseline-io/conventions/stablebaseline-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/stablebaseline-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/stablebaseline-io/conventions/stablebaseline-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stablebaseline-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://stablebaseline.io/trust
- group: auth
  href: https://artifacts.apis.io/stablebaseline-io/authentication/stablebaseline-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stablebaseline-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/stablebaseline-io/errors/stablebaseline-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stablebaseline-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stablebaseline-io/conformance/stablebaseline-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stablebaseline-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stablebaseline-io/llms/stablebaseline-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stablebaseline-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/stablebaseline-io/well-known/stablebaseline-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stablebaseline-io-security.txt
- group: agent
  href: https://artifacts.apis.io/stablebaseline-io/well-known/stablebaseline-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stablebaseline-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/stablebaseline-io/hosts/stablebaseline-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stablebaseline-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/stablebaseline-io/vendors/stablebaseline-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stablebaseline-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/stablebaseline-io/packages/stablebaseline-io-packages.yml
  title: ''
  type: SDKs
  url: packages/stablebaseline-io-packages.yml
- group: build
  href: https://artifacts.apis.io/stablebaseline-io/packages/stablebaseline-io-packages.yml
  title: ''
  type: Packages
  url: packages/stablebaseline-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stablebaseline.io/terms
- group: auth
  title: ''
  type: Security
  url: https://stablebaseline.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stablebaseline.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://stablebaseline.io/pricing
- group: other
  title: ''
  type: Leadership
  url: https://stablebaseline.io/solutions/management
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stablebaseline
- group: docs
  title: ''
  type: Documentation
  url: https://stablebaseline.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://stablebaseline.io/docs/mcp/setup
- group: auth
  href: https://artifacts.apis.io/stablebaseline-io/security/stablebaseline-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stablebaseline-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stablebaseline-io/security/stablebaseline-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stablebaseline-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stablebaseline-io/security/stablebaseline-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stablebaseline-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stablebaseline.io/
created: '2026-11-25'
description: Stable Baseline provides an all‑in‑one workspace for documents, diagrams, whiteboards, decks, plans, databases, dashboards and forms, featuring Orbit – an AI assistant on every page – and AI agents that execute tasks within user‑defined rules. Made by Orixian Solutions Pty Ltd, it targets small‑business teams seeking integrated collaboration and AI‑enhanced productivity across the Australian market.
image: https://stablebaseline.io/images/brand/og-card.png
jsonld:
- class_count: 2
  name: Stablebaseline Io Context
  property_count: 1
  slug: stablebaseline-io-context
layout: provider
modified: '2026-11-25'
name: Stable Baseline
nav: Providers
network: true
overview: 'Stable Baseline publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Agents API, Billing API, Blueprints API, and 19 more. Tagged areas include Business, Collaboration, Artificial Intelligence, Workspace, and Australia.


  The Stable Baseline catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stable Baseline''s developer surface includes CLI, authentication, pricing, documentation, getting-started guide, and 29 more developer resources.'
plans:
- name: Stable Baseline Plans Pricing
  plan_count: 4
  slug: stablebaseline-io-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Stable Baseline API Rules
  rule_count: 70
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 5
  slug: stablebaseline-io-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 51.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.26
  coverage:
    artifact_dirs: 25
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 61.7
    developer_ergonomics: 50.6
    discoverability: 85.7
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Stable Baseline Authentication
  slug: stablebaseline-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Stable Baseline Domain Security
  slug: stablebaseline-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Stable Baseline Vulnerability Disclosure
  slug: stablebaseline-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Stable Baseline Trust Center
  slug: stablebaseline-io-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: stablebaseline-io-change-subscription
  slug: stablebaseline-io-change-subscription
  url: https://artifacts.apis.io/stablebaseline-io/skills/stablebaseline-io-change-subscription.md
- name: stablebaseline-io-create-and-run-workflow
  slug: stablebaseline-io-create-and-run-workflow
  url: https://artifacts.apis.io/stablebaseline-io/skills/stablebaseline-io-create-and-run-workflow.md
- name: stablebaseline-io-create-organisation-workspace-project
  slug: stablebaseline-io-create-organisation-workspace-project
  url: https://artifacts.apis.io/stablebaseline-io/skills/stablebaseline-io-create-organisation-workspace-project.md
slug: stablebaseline-io
tags:
- Business
- Collaboration
- Artificial Intelligence
- Workspace
- Australia
- Company
website: https://stablebaseline.io/
---
