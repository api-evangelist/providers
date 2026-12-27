---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Diode service API that the open-source pcb CLI talks to. The PCB docs say the workspace endpoint "diode.computer" resolves application and API URLs under app.diode.computer and api.diode.computer,
  name: Diode API
  slug: diode-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/diode-computers-inc/plans/diode-computers-inc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/diode-computers-inc-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/diode-computers-inc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/diode-computers-inc/cli/diode-computers-inc-cli.yml
  title: ''
  type: CLI
  url: cli/diode-computers-inc-cli.yml
- group: operate
  href: https://artifacts.apis.io/diode-computers-inc/changelog/diode-computers-inc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/diode-computers-inc-changelog.yml
- group: auth
  href: https://artifacts.apis.io/diode-computers-inc/authentication/diode-computers-inc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/diode-computers-inc-authentication.yml
- group: design
  href: https://artifacts.apis.io/diode-computers-inc/lifecycle/diode-computers-inc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/diode-computers-inc-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/diode-computers-inc/llms/diode-computers-inc-pcb-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/diode-computers-inc-pcb-docs-llms.txt
- group: agent
  href: https://artifacts.apis.io/diode-computers-inc/llms/diode-computers-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/diode-computers-inc-llms.txt
- group: other
  href: https://artifacts.apis.io/diode-computers-inc/a2a/diode-computers-inc-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/diode-computers-inc-a2a.yml
- group: agent
  href: https://artifacts.apis.io/diode-computers-inc/mcp/diode-computers-inc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/diode-computers-inc-mcp.yml
- group: agent
  href: https://artifacts.apis.io/diode-computers-inc/well-known/diode-computers-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/diode-computers-inc-well-known.yml
- group: other
  href: https://artifacts.apis.io/diode-computers-inc/hosts/diode-computers-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/diode-computers-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/diode-computers-inc/vendors/diode-computers-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/diode-computers-inc-vendors.yml
- group: build
  href: https://artifacts.apis.io/diode-computers-inc/packages/diode-computers-inc-packages.yml
  title: ''
  type: SDKs
  url: packages/diode-computers-inc-packages.yml
- group: build
  href: https://artifacts.apis.io/diode-computers-inc/packages/diode-computers-inc-packages.yml
  title: ''
  type: Packages
  url: packages/diode-computers-inc-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.diode.computer/
- group: auth
  href: https://artifacts.apis.io/diode-computers-inc/security/diode-computers-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diode-computers-inc-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pcb.new
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pcb.new/pages/quickstart
- group: company
  title: ''
  type: Blog
  url: https://blog.diode.computer/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/diodeinc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.diode.computer/privacy
- group: start
  title: ''
  type: Portal
  url: https://build.diode.computer/
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/diode-inc
- group: other
  title: ''
  type: X
  url: https://x.com/diodeinc
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/Diode
created: '2026-12-15'
description: Diode Computers, Inc. (Diode) is a Y Combinator- and a16z-backed company in Brooklyn, New York, that designs and makes custom circuit boards with AI. Customers give it a description, block diagram or KiCad project. Its AI agent and electrical engineers turn that into a schematic and layout written as code. Every design is checked against the fab's rules before boards are made, then Diode sources the parts and assembles the boards in-house. You can use the self-serve web app at build.diode.computer or hire its engineers. Diode also maintains open-source PCB tooling (the pcb CLI) documented at docs.pcb.new.
image: https://www.diode.computer/og.png
layout: provider
mcp_servers:
- description: 'Diode''s own llms.txt ("Connect an agent (MCP)") documents a remote MCP server that lets an agent such as Claude or Codex work in a user''s Diode workspace: create boards, search Diode''s registry of reu'
  name: Diode MCP server
  slug: diode-registry
modified: '2026-12-15'
name: Diode Computers, Inc.
nav: Providers
network: true
overview: 'Diode Computers, Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Electronics, Circuit Boards, and PCB Design.


  Diode Computers, Inc.''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, engineering blog, developer portal, and 19 more developer resources.'
plans:
- name: Diode Computers, Inc. Plans Pricing
  plan_count: 2
  slug: diode-computers-inc-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Diode Computers, Inc. Rate Limits
  slug: diode-computers-inc-rate-limits
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 15.1
      score: 11.2
      weight: 0.15
    base: 28.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.97
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 11.2
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.8
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Diode Computers, Inc. Authentication
  slug: diode-computers-inc-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Diode Computers, Inc. Domain Security
  slug: diode-computers-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 6
skills:
- name: importing-kicad-projects
  slug: diode-computers-inc-importing-kicad-projects
  url: https://artifacts.apis.io/diode-computers-inc/skills/diode-computers-inc-importing-kicad-projects.md
- name: librarian
  slug: diode-computers-inc-librarian
  url: https://artifacts.apis.io/diode-computers-inc/skills/diode-computers-inc-librarian.md
- name: diodecomputersinc
  slug: diode-computers-inc-pcb-docs-skill
  url: https://artifacts.apis.io/diode-computers-inc/skills/diode-computers-inc-pcb-docs-skill.md
- name: registry-search
  slug: diode-computers-inc-registry-search
  url: https://artifacts.apis.io/diode-computers-inc/skills/diode-computers-inc-registry-search.md
- name: spice-sim
  slug: diode-computers-inc-spice-sim
  url: https://artifacts.apis.io/diode-computers-inc/skills/diode-computers-inc-spice-sim.md
- name: zener-language
  slug: diode-computers-inc-zener-language
  url: https://artifacts.apis.io/diode-computers-inc/skills/diode-computers-inc-zener-language.md
slug: diode-computers-inc
tags:
- Company
- Hardware
- Electronics
- Circuit Boards
- PCB Design
- Manufacturing
- Artificial Intelligence
- Developer Tools
website: https://www.diode.computer/
---
