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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API to create workspaces, load molecular structures, create and rename scenes, and add visualization components. Bearer-token auth. Powers the MARA workspace builder, the official Nanome MCP serv
  name: Nanome Workspaces API
  slug: nanome-workspaces-api
- description: Account and session API (e.g. GET /user/session to validate a token).
  name: Nanome Account API
  slug: nanome-account-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/nanome/plans/nanome-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nanome-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://nanome.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nanome.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.nanome.ai
- group: company
  title: ''
  type: Blog
  url: https://nanome.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://nanome.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://mara.nanome.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nanome.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nanome.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nanome-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://nanome.statuspage.io
- group: auth
  href: https://artifacts.apis.io/nanome/authentication/nanome-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nanome-authentication.yml
- group: build
  href: https://artifacts.apis.io/nanome/packages/nanome-packages.yml
  title: ''
  type: Packages
  url: packages/nanome-packages.yml
- group: build
  href: https://artifacts.apis.io/nanome/packages/nanome-packages.yml
  title: ''
  type: SDKs
  url: packages/nanome-packages.yml
- group: agent
  href: https://artifacts.apis.io/nanome/mcp/nanome-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nanome-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nanome/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nanome/lifecycle/nanome-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nanome-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nanome/conventions/nanome-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nanome-conventions.yml
- group: design
  href: https://artifacts.apis.io/nanome/errors/nanome-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nanome-error-codes.yml
- group: design
  href: https://artifacts.apis.io/nanome/data-model/nanome-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nanome-data-model.yml
- group: design
  href: https://artifacts.apis.io/nanome/conformance/nanome-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nanome-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nanome/well-known/nanome-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nanome-well-known.yml
- group: auth
  href: https://artifacts.apis.io/nanome/security/nanome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nanome-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nanome/llms/nanome-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nanome-llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nanome-ai/claude-code-nanome-plugin
created: '2026-07-17'
description: Nanome is a collaborative workspace for drug discovery — molecular visualization and design in VR/XR and the browser, backed by an in-session AI assistant called MARA. Scientists and agents load protein and small-molecule structures from public databases (RCSB PDB, AlphaFold, PubChem, ChEMBL, SWISS-MODEL, COD), organize them into scenes with rich visual representations (cartoons, surfaces, ball-and-stick, interactions), and collaborate inside shared 3D workspaces. Nanome exposes a REST Workspaces API (workspaces.nanome.ai) and an official Model Context Protocol (MCP) server so agents can build and populate workspaces programmatically, plus a Python library (nanome-lib) for authoring plugins. Surfaced as a portfolio company of Bullpen Capital and enriched into the API Evangelist network.
image: https://nanome.ai/MR_preview.jpg
layout: provider
mcp_servers:
- description: MCP server; 5 tools listed.
  name: Nanome MCP Server
  slug: nanome
modified: '2026-07-20'
name: Nanome
nav: Providers
network: true
overview: 'Nanome is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drug Discovery, Molecular Visualization, Life Sciences, and Cheminformatics.


  Nanome''s developer surface includes documentation, engineering blog, pricing, signup flow, authentication, and 20 more developer resources.'
plans:
- name: Nanome Plans Pricing
  plan_count: 6
  slug: nanome-plans-pricing
random_paper: 38
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    base: 29.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.15
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 30.2
  provenance:
    conformance: derived
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nanome/nanome-2026-08-07T184617.png
security:
- kind: authentication
  name: Nanome Authentication
  slug: nanome-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nanome Domain Security
  slug: nanome-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: nanome-auth
  slug: nanome-auth
  url: https://artifacts.apis.io/nanome/skills/nanome-auth.md
- name: nanome-workspace
  slug: nanome-workspace
  url: https://artifacts.apis.io/nanome/skills/nanome-workspace.md
slug: nanome
tags:
- Company
- Drug Discovery
- Molecular Visualization
- Life Sciences
- Cheminformatics
- Structural Biology
- Virtual Reality
- Collaboration
- Artificial Intelligence
website: https://nanome.ai
---
