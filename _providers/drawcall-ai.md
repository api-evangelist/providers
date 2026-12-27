---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Drawcall API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: Drawcall API
  slug: drawcall-ai-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/drawcall-ai/plans/drawcall-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/drawcall-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/drawcall-ai/rules/drawcall-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/drawcall-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/drawcall-ai/vocabulary/drawcall-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/drawcall-ai-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/drawcall-ai/cli/drawcall-ai-cli.yml
  title: ''
  type: CLI
  url: cli/drawcall-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/drawcall-ai/conformance/drawcall-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/drawcall-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/drawcall-ai/llms/drawcall-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drawcall-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/drawcall-ai/well-known/drawcall-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/drawcall-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/drawcall-ai/hosts/drawcall-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/drawcall-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/drawcall-ai/vendors/drawcall-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/drawcall-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drawcall.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drawcall.ai/privacy/
- group: auth
  href: https://artifacts.apis.io/drawcall-ai/security/drawcall-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drawcall-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://drawcall.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://drawcall.ai/docs/
- group: company
  title: ''
  type: Blog
  url: https://drawcall.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://drawcall.ai/#pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/drawcall-ai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/drawcall-ai/game-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/drawcall-ai/claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/drawcall-ai/uikitml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/drawcall-ai/rig
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/drawcall-ai/praxis
coverage:
  checked: '2026-11-06'
  detail: Documentation is publicly available but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec was found.
  evidence:
  - status: 200
    url: https://drawcall.ai/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: Drawcall provides visual design tools, reusable 3D assets, and open‑source solutions for agentic 3D development. It offers a design workspace, a market of agent‑ready assets, and integrates with AI agents to streamline web‑native 3D application creation.
image: https://drawcall.ai/social/home.png
layout: provider
modified: '2026-11-06'
name: Drawcall
nav: Providers
network: true
overview: 'Drawcall is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D, Design, Artificial Intelligence, and Assets.


  The Drawcall catalog on APIs.io includes 1 Spectral governance ruleset.


  Drawcall''s developer surface includes CLI, documentation, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Drawcall Plans Pricing
  plan_count: 2
  slug: drawcall-ai-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Drawcall API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: drawcall-ai-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 27.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.6
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 10.7
    developer_ergonomics: 27.2
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 27.6
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Drawcall Domain Security
  slug: drawcall-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: drawcall-ai
tags:
- Company
- 3D
- Design
- Artificial Intelligence
- Assets
- Open Source
website: https://drawcall.ai/
---
