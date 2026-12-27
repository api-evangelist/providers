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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: docs
  title: ''
  type: APIReference
  url: https://strandsagents.com/docs/user-guide/shell/reference/
- group: operate
  href: https://artifacts.apis.io/strandsagents/changelog/strandsagents-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/strandsagents-changelog.yml
- group: auth
  href: https://artifacts.apis.io/strandsagents/authentication/strandsagents-authentication.yml
  title: ''
  type: Authentication
  url: authentication/strandsagents-authentication.yml
- group: agent
  href: https://artifacts.apis.io/strandsagents/llms/strandsagents-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strandsagents-llms.txt
- group: agent
  href: https://artifacts.apis.io/strandsagents/well-known/strandsagents-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/strandsagents-well-known.yml
- group: other
  href: https://artifacts.apis.io/strandsagents/hosts/strandsagents-hosts.yml
  title: ''
  type: Hosts
  url: hosts/strandsagents-hosts.yml
- group: other
  href: https://artifacts.apis.io/strandsagents/vendors/strandsagents-vendors.yml
  title: ''
  type: Vendors
  url: vendors/strandsagents-vendors.yml
- group: build
  href: https://artifacts.apis.io/strandsagents/packages/strandsagents-packages.yml
  title: ''
  type: SDKs
  url: packages/strandsagents-packages.yml
- group: build
  href: https://artifacts.apis.io/strandsagents/packages/strandsagents-packages.yml
  title: ''
  type: Packages
  url: packages/strandsagents-packages.yml
- group: auth
  href: https://artifacts.apis.io/strandsagents/security/strandsagents-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strandsagents-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://strandsagents.com/
- group: docs
  title: ''
  type: Documentation
  url: https://strandsagents.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://strandsagents.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/strands-agents
- group: start
  title: ''
  type: GettingStarted
  url: https://strandsagents.com/docs/user-guide/harness/quickstart/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/strands-agents/harness-sdk
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/strands-agents/agent-sop
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/strands-agents/samples
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/strands-agents/box
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/strands-agents/evals
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/strands-agents/devtools
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/strands-agents/stash
coverage:
  checked: '2026-10-22'
  detail: Documentation pages return HTML shells and redirect scripts, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://strandsagents.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-21'
description: Strands Agents provides an open-source toolkit for building, deploying, and managing production AI agents. It offers a modular harness, SDKs for multiple languages, sandboxing, evaluation tools, and a marketplace of integrations. The platform enables developers to compose complex multi-agent systems, enforce policy, and monitor performance, aiming to accelerate AI agent adoption in real-world applications.
image: https://strandsagents.com/og-image.png
layout: provider
modified: '2026-10-21'
name: Strands Agents
nav: Providers
network: true
overview: 'Strands Agents is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Open Source, Toolkit, and Agents.


  Strands Agents'' developer surface includes API reference, changelog, authentication, documentation, engineering blog, getting-started guide, and 16 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    base: 20.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.94
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.1
    discoverability: 55.4
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/strandsagents/strandsagents-2026-11-03T143854.png
security:
- kind: authentication
  name: Strands Agents Authentication
  slug: strandsagents-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: Strands Agents Domain Security
  slug: strandsagents-domain-security
  summary_line: TLSv1.3 · HSTS
slug: strandsagents
tags:
- Company
- Artificial Intelligence
- Open Source
- Toolkit
- Agents
website: https://strandsagents.com/
---
