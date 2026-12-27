---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Mana Agentic Access
  operation_count: 22
  slug: mana-am-agentic-access
  summary_line: 22 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.mana.am
  baseurl_source: declared
  description: Agent discovery, MCP, and NLWeb-style surfaces
  name: Mana Agents API
  slug: mana-am-agents-api
- baseURL: https://api.mana.am
  baseurl_source: declared
  description: Public app share data
  name: Mana Apps API
  slug: mana-am-apps-api
- baseURL: https://api.mana.am
  baseurl_source: declared
  description: Public discovery feed and tags
  name: Mana Community API
  slug: mana-am-community-api
- baseURL: https://api.mana.am
  baseurl_source: declared
  description: The Discovery API from Mana — 1 operation(s) for discovery.
  name: Mana Discovery API
  slug: mana-am-discovery-api
- baseURL: https://api.mana.am
  baseurl_source: declared
  description: Public creator profiles
  name: Mana Users API
  slug: mana-am-users-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/mana-am/capabilities/mana-am-capability-edges.yml
  title: Mana Business Capability Map
  type: CapabilityMap
  url: capabilities/mana-am-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mana-am/agentic-access/mana-am-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mana-am-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mana-am/plans/mana-am-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mana-am-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mana-am/rules/mana-am-rules.yml
  title: ''
  type: Spectral
  url: rules/mana-am-rules.yml
- group: design
  href: https://artifacts.apis.io/mana-am/json-ld/mana-am-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mana-am-context.jsonld
- group: design
  href: https://artifacts.apis.io/mana-am/vocabulary/mana-am-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mana-am-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mana-am/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mana-am/data-model/mana-am-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mana-am-data-model.yml
- group: build
  href: https://artifacts.apis.io/mana-am/cli/mana-am-cli.yml
  title: ''
  type: CLI
  url: cli/mana-am-cli.yml
- group: design
  href: https://artifacts.apis.io/mana-am/conventions/mana-am-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mana-am-conventions.yml
- group: design
  href: https://artifacts.apis.io/mana-am/conventions/mana-am-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mana-am-conventions.yml
- group: start
  href: https://artifacts.apis.io/mana-am/sandbox/mana-am-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mana-am-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/mana-am/authentication/mana-am-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mana-am-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://mana.am/status
- group: design
  href: https://artifacts.apis.io/mana-am/lifecycle/mana-am-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mana-am-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mana-am/errors/mana-am-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mana-am-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mana-am/conformance/mana-am-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mana-am-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mana-am/llms/mana-am-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mana-am-llms.txt
- group: other
  href: https://artifacts.apis.io/mana-am/a2a/mana-am-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mana-am-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mana-am/mcp/mana-am-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mana-am-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mana-am/well-known/mana-am-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mana-am-well-known.yml
- group: other
  href: https://artifacts.apis.io/mana-am/hosts/mana-am-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mana-am-hosts.yml
- group: other
  href: https://artifacts.apis.io/mana-am/vendors/mana-am-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mana-am-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mana.am/en/terms
- group: operate
  title: ''
  type: Support
  url: https://mana.am/en/support
- group: start
  title: ''
  type: Sandbox
  url: https://mana.am/api/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mana.am/en/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://mana.am/en/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mana-am
- group: docs
  title: ''
  type: Documentation
  url: https://mana.am/docs/mcp
- group: operate
  title: ''
  type: ChangeLog
  url: https://mana.am/en/changelog
- group: company
  title: ''
  type: Blog
  url: https://mana.am/en/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.mana.am`
- group: docs
  title: ''
  type: APIReference
  url: https://mana.am/api/reference.md
- group: auth
  href: https://artifacts.apis.io/mana-am/security/mana-am-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mana-am-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mana.am/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mana-am/am-i-chinese
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mana-am/agent-presence
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mana-am/coterm
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mana-am/agent-tracker
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mana.am/.well-known/agent-skills/index.json
created: '2026-11-17'
description: Mana is an iPhone‑first personal AI agent platform that lets users create software, games, tools and data reports by natural‑language conversation. The app writes, runs, fixes and ships code directly on the iPhone, enabling creators to share and remix creations via mana.am links without needing Xcode or traditional app release processes.
image: https://mana.am/api/og?title=Mana%3A+Create%2C+Play+%26+Remix&desc=Say+it.+Mana+builds+it.&locale=en
jsonld:
- class_count: 11
  name: Mana Am Context
  property_count: 33
  slug: mana-am-context
layout: provider
mcp_servers:
- description: Remote MCP server at mana.am.
  name: Mana MCP Server
  slug: mana-am-mcp-yml
modified: '2026-11-17'
name: Mana
nav: Providers
network: true
overview: 'Mana publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agents API, Apps API, Community API, and 2 more. Tagged areas include Artificial Intelligence, Personal Agent, I Phone, No-Code, and Creative Tools.


  The Mana catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mana''s developer surface includes CLI, sandbox, authentication, support, pricing, documentation, changelog, and 34 more developer resources.'
plans:
- name: Mana Plans Pricing
  plan_count: 3
  slug: mana-am-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Mana API Rules
  rule_count: 67
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 9
  slug: mana-am-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.99
  coverage:
    artifact_dirs: 28
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 63.3
    developer_ergonomics: 57.6
    discoverability: 76.7
    operational_transparency: 33.3
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Mana Authentication
  slug: mana-am-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mana Domain Security
  slug: mana-am-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: mana-am-ask-product-context
  slug: mana-am-ask-product-context
  url: https://artifacts.apis.io/mana-am/skills/mana-am-ask-product-context.md
slug: mana-am
tags:
- Artificial Intelligence
- Personal Agent
- I Phone
- No-Code
- Creative Tools
website: https://mana.am/
---
