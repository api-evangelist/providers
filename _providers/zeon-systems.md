---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Zeon lab-automation platform as reached by developers and agents: the zeon CLI syncs project files to the Zeon cloud, loads them on a per-account cloud simulation instance, runs skills and workflo'
  name: Zeon Platform (zeon CLI)
  slug: zeon-platform
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/zeon-systems/llms/zeon-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zeon-systems-llms.txt
- group: agent
  href: https://artifacts.apis.io/zeon-systems/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/zeon-systems/cli/zeon-systems-cli.yml
  title: ''
  type: CLI
  url: cli/zeon-systems-cli.yml
- group: auth
  href: https://artifacts.apis.io/zeon-systems/authentication/zeon-systems-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zeon-systems-authentication.yml
- group: design
  href: https://artifacts.apis.io/zeon-systems/errors/zeon-systems-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zeon-systems-error-codes.yml
- group: other
  href: https://artifacts.apis.io/zeon-systems/hosts/zeon-systems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zeon-systems-hosts.yml
- group: build
  href: https://artifacts.apis.io/zeon-systems/integrations/zeon-systems-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zeon-systems-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zeon-systems/vendors/zeon-systems-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zeon-systems-vendors.yml
- group: build
  href: https://artifacts.apis.io/zeon-systems/packages/zeon-systems-packages.yml
  title: ''
  type: SDKs
  url: packages/zeon-systems-packages.yml
- group: build
  href: https://artifacts.apis.io/zeon-systems/packages/zeon-systems-packages.yml
  title: ''
  type: Packages
  url: packages/zeon-systems-packages.yml
- group: auth
  href: https://artifacts.apis.io/zeon-systems/security/zeon-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeon-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zeonsystems.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://readme.zeonsystems.app/docs/what-is-zeon-systems
- group: start
  title: ''
  type: GettingStarted
  url: https://readme.zeonsystems.app/docs/your-first-project
- group: company
  title: ''
  type: Blog
  url: https://www.zeonsystems.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zeonsystems
- group: start
  title: ''
  type: Login
  url: https://zeonsystems.app/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zeon-systems/
- group: other
  title: ''
  type: X
  url: https://x.com/zeonsystems
- group: company
  title: ''
  type: Careers
  url: https://www.zeonsystems.ai/careers
created: '2026-12-24'
description: 'Zeon Systems (styled "zeon systems") is a Y Combinator-backed company building AI-powered robotics for scientific automation: robots that run complete lab experiments on the instruments already in a lab, with AI monitoring every step. Developers and coding agents build projects of Python skills, JSON workflow graphs, worlds and objects, test them in a cloud simulation and run them on robot hardware through the zeon CLI (PyPI package zeon), authenticated with personal API tokens. Zeon documents no public REST API or machine-readable contract; it publishes an llms.txt docs index and an official agent skill.'
image: https://framerusercontent.com/assets/LV5U5SMaeoS3xkZSxyndDoV8U1w.png
layout: provider
modified: '2026-12-24'
name: Zeon Systems
nav: Providers
network: true
overview: 'Zeon Systems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Lab Automation, Scientific Automation, Artificial Intelligence, and Scientific Research.


  Zeon Systems'' developer surface includes CLI, authentication, documentation, getting-started guide, engineering blog, and 15 more developer resources.'
plans:
- name: Zeon Systems Plans Pricing
  plan_count: 0
  slug: zeon-systems-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Zeon Systems Rate Limits
  slug: zeon-systems-rate-limits
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 21.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.5
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 4.8
  provenance:
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Zeon Systems Authentication
  slug: zeon-systems-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Zeon Systems Domain Security
  slug: zeon-systems-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: zeon-projects
  slug: zeon-systems-zeon-projects
  url: https://artifacts.apis.io/zeon-systems/skills/zeon-systems-zeon-projects.md
slug: zeon-systems
tags:
- Robotics
- Lab Automation
- Scientific Automation
- Artificial Intelligence
- Scientific Research
- CLI
- Agent Skills
website: https://www.zeonsystems.ai/
---
