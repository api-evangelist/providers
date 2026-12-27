---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/copilotkit/hosts/copilotkit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/copilotkit-hosts.yml
- group: other
  href: https://artifacts.apis.io/copilotkit/vendors/copilotkit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/copilotkit-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CopilotKit
- group: auth
  href: https://artifacts.apis.io/copilotkit/security/copilotkit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/copilotkit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://copilotkit.dev/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/copilotkit/CopilotKit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/copilotkit/OpenBot
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/copilotkit/OpenIntelligentUI
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/copilotkit/OpenDuet
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/copilotkit/OpenTag
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/copilotkit/aimock
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/copilotkit/channels-sdk
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/copilotkit/pathfinder
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/copilotkit/agents-everywhere-starter-kit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/copilotkit/outpost
coverage:
  checked: '2026-10-16'
  detail: The provider's website https://copilotkit.dev/ redirects and contains no machine‑readable API specification.
  evidence:
  - status: 301
    url: https://copilotkit.dev/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-16'
description: CopilotKit builds AI‑powered developer tools that streamline the creation, testing, and deployment of AI agents. Their platform offers a suite of components—including a VS Code extension, mock infrastructure, oversight dashboards, knowledge‑base search, and intelligent support outpost—to help developers integrate large language models into applications with reliable tooling, observability, and rapid iteration.
image: https://www.copilotkit.dev/og-image.png
layout: provider
modified: '2026-10-16'
name: CopilotKit
nav: Providers
network: true
overview: CopilotKit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Developer Tools, Platform, and Automation.
random_paper: 10
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.75
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 6.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 4.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/copilotkit/copilotkit-2026-11-03T125304.png
security:
- kind: domain-security
  name: CopilotKit Domain Security
  slug: copilotkit-domain-security
  summary_line: TLSv1.3 · DMARC
slug: copilotkit
tags:
- Company
- Artificial Intelligence
- Developer Tools
- Platform
- Automation
website: https://copilotkit.dev/
---
