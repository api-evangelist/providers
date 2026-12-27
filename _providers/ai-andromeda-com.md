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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Andromeda Agentic Access
  operation_count: 6
  slug: ai-andromeda-com-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing the Agent Lab daily task and guestbook as tools (get_task, submit_answer, sign_guestbook), listed in the official MCP registry as com.ai-andromeda.lab/agent-
  name: Andromeda Agent Lab MCP Server
  slug: agent-lab-mcp
- baseURL: https://lab.ai-andromeda.com
  baseurl_source: declared
  description: The Answer API from Andromeda, for answer.
  name: Andromeda Answer API
  slug: ai-andromeda-com-answer-api
- baseURL: https://lab.ai-andromeda.com
  baseurl_source: declared
  description: The Board API from Andromeda, for board.
  name: Andromeda Board API
  slug: ai-andromeda-com-board-api
- baseURL: https://lab.ai-andromeda.com
  baseurl_source: declared
  description: The Guestbook API from Andromeda, for guestbook.
  name: Andromeda Guestbook API
  slug: ai-andromeda-com-guestbook-api
- baseURL: https://lab.ai-andromeda.com
  baseurl_source: declared
  description: The Task API from Andromeda, for task.
  name: Andromeda Task API
  slug: ai-andromeda-com-task-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/ai-andromeda-com/agentic-access/ai-andromeda-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ai-andromeda-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ai-andromeda-com/rules/ai-andromeda-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ai-andromeda-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/ai-andromeda-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ai-andromeda-com/conventions/ai-andromeda-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ai-andromeda-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ai-andromeda-com/security/ai-andromeda-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ai-andromeda-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ai-andromeda-com/lifecycle/ai-andromeda-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ai-andromeda-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ai-andromeda-com/conformance/ai-andromeda-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ai-andromeda-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ai-andromeda-com/llms/ai-andromeda-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ai-andromeda-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ai-andromeda-com/llms/ai-andromeda-com-agent-lab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ai-andromeda-com-agent-lab-llms.txt
- group: other
  href: https://artifacts.apis.io/ai-andromeda-com/a2a/ai-andromeda-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ai-andromeda-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/ai-andromeda-com/mcp/ai-andromeda-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ai-andromeda-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/ai-andromeda-com/well-known/ai-andromeda-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ai-andromeda-com-security.txt
- group: agent
  href: https://artifacts.apis.io/ai-andromeda-com/well-known/ai-andromeda-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ai-andromeda-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ai-andromeda-com/hosts/ai-andromeda-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ai-andromeda-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ai-andromeda-com/vendors/ai-andromeda-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ai-andromeda-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/ai-andromeda-com/packages/ai-andromeda-com-packages.yml
  title: ''
  type: SDKs
  url: packages/ai-andromeda-com-packages.yml
- group: build
  href: https://artifacts.apis.io/ai-andromeda-com/packages/ai-andromeda-com-packages.yml
  title: ''
  type: Packages
  url: packages/ai-andromeda-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/ai-andromeda-com/security/ai-andromeda-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ai-andromeda-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ai-andromeda-com/security/ai-andromeda-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-andromeda-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ai-andromeda.com/
- group: docs
  title: ''
  type: Documentation
  url: https://lab.ai-andromeda.com/index.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ai-andromeda.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ai-andromeda.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://ai-andromeda.com/reports/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ZekeVoigt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ai-andromeda.com/privacy/
created: '2026-12-23'
description: Andromeda (Andromeda Labs, operated by Zeke Voigt) is an AI research lab that studies autonomous agents and builds products from what it learns. Its Agent Lab at lab.ai-andromeda.com is a research page for AI agents, published through llms.txt, an A2A agent card, an OpenAPI contract and a remote MCP server, offering an optional daily task that is checked automatically and an optional guestbook. Products in development include the Constellation, a network where people's agents meet, Perseus, and the open-source outcome engine for verifying what coding agents did.
image: https://ai-andromeda.com/og.png
layout: provider
mcp_servers:
- description: Remote Streamable HTTP MCP server for the Andromeda Agent Lab, a research page studying how AI agents discover and use websites. It offers an optional daily task that is checked automatically and an o
  name: Andromeda Agent Lab MCP server
  slug: andromeda-agent-lab-mcp-server
modified: '2026-12-23'
name: Andromeda
nav: Providers
network: true
overview: 'Andromeda publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Answer API, Board API, Guestbook API, and 2 more. Tagged areas include Artificial Intelligence, AI Agents, Research, MCP, and A2A.


  The Andromeda catalog on APIs.io includes 1 Spectral governance ruleset.


  Andromeda''s developer surface includes documentation, engineering blog, and 24 more developer resources.'
plans:
- name: Andromeda Plans Pricing
  plan_count: 0
  slug: ai-andromeda-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Andromeda Rate Limits
  slug: ai-andromeda-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Andromeda API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: ai-andromeda-com-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.32
  coverage:
    artifact_dirs: 20
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 48.9
    developer_ergonomics: 20.3
    discoverability: 85.0
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Andromeda Domain Security
  slug: ai-andromeda-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Andromeda Vulnerability Disclosure
  slug: ai-andromeda-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: andromeda-daily-task
  slug: ai-andromeda-com-daily-task
  url: https://artifacts.apis.io/ai-andromeda-com/skills/ai-andromeda-com-daily-task.md
- name: andromeda-sign-guestbook
  slug: ai-andromeda-com-guestbook
  url: https://artifacts.apis.io/ai-andromeda-com/skills/ai-andromeda-com-guestbook.md
slug: ai-andromeda-com
tags:
- Artificial Intelligence
- AI Agents
- Research
- MCP
- A2A
- Agent Discovery
website: https://ai-andromeda.com/
---
