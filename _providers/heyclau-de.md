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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: HeyClaude Agentic Access
  operation_count: 43
  slug: heyclau-de-agentic-access
  summary_line: 43 operations · 15 acting
api_count: 1
apis:
- baseURL: https://heyclau.de
  baseurl_source: declared
  description: The Admin API from HeyClaude — 3 operation(s) for admin.
  name: HeyClaude Admin API
  slug: heyclau-de-admin-api
- baseURL: https://heyclau.de
  baseurl_source: declared
  description: The Commercial API from HeyClaude — 1 operation(s) for commercial.
  name: HeyClaude Commercial API
  slug: heyclau-de-commercial-api
- baseURL: https://heyclau.de
  baseurl_source: declared
  description: The Distribution API from HeyClaude — 10 operation(s) for distribution.
  name: HeyClaude Distribution API
  slug: heyclau-de-distribution-api
- baseURL: https://heyclau.de
  baseurl_source: declared
  description: The Dynamic API from HeyClaude — 8 operation(s) for dynamic.
  name: HeyClaude Dynamic API
  slug: heyclau-de-dynamic-api
- baseURL: https://heyclau.de
  baseurl_source: declared
  description: The Jobs API from HeyClaude — 2 operation(s) for jobs.
  name: HeyClaude Jobs API
  slug: heyclau-de-jobs-api
- baseURL: https://heyclau.de
  baseurl_source: declared
  description: The MCP API from HeyClaude — 1 operation(s) for mcp.
  name: HeyClaude MCP API
  slug: heyclau-de-mcp-api
- baseURL: https://heyclau.de
  baseurl_source: declared
  description: The Newsletter API from HeyClaude — 4 operation(s) for newsletter.
  name: HeyClaude Newsletter API
  slug: heyclau-de-newsletter-api
- baseURL: https://heyclau.de
  baseurl_source: declared
  description: The Registry API from HeyClaude — 9 operation(s) for registry.
  name: HeyClaude Registry API
  slug: heyclau-de-registry-api
- baseURL: https://heyclau.de
  baseurl_source: declared
  description: The Submissions API from HeyClaude — 1 operation(s) for submissions.
  name: HeyClaude Submissions API
  slug: heyclau-de-submissions-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/heyclau-de/capabilities/heyclau-de-capability-edges.yml
  title: HeyClaude Business Capability Map
  type: CapabilityMap
  url: capabilities/heyclau-de-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/heyclau-de/agentic-access/heyclau-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/heyclau-de-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/heyclau-de/rules/heyclau-de-rules.yml
  title: ''
  type: Spectral
  url: rules/heyclau-de-rules.yml
- group: design
  href: https://artifacts.apis.io/heyclau-de/json-ld/heyclau-de-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/heyclau-de-context.jsonld
- group: design
  href: https://artifacts.apis.io/heyclau-de/vocabulary/heyclau-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/heyclau-de-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/heyclau-de/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/heyclau-de/data-model/heyclau-de-data-model.yml
  title: ''
  type: DataModel
  url: data-model/heyclau-de-data-model.yml
- group: design
  href: https://artifacts.apis.io/heyclau-de/errors/heyclau-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/heyclau-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/heyclau-de/conformance/heyclau-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heyclau-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heyclau-de/llms/heyclau-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heyclau-de-llms.txt
- group: auth
  href: https://artifacts.apis.io/heyclau-de/well-known/heyclau-de-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/heyclau-de-security.txt
- group: agent
  href: https://artifacts.apis.io/heyclau-de/well-known/heyclau-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heyclau-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/heyclau-de/hosts/heyclau-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heyclau-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/heyclau-de/vendors/heyclau-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heyclau-de-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://heyclau.de/tags/webhooks
- group: auth
  title: ''
  type: Security
  url: https://heyclau.de/tags/security
- group: start
  title: ''
  type: Sandbox
  url: https://heyclau.de/tags/sandbox
- group: build
  title: ''
  type: SDKs
  url: https://heyclau.de/tags/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heyclau.de/tags/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://heyclau.de/tags/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://heyclau.de/tags/news
- group: other
  title: ''
  type: Leadership
  url: https://heyclau.de/tags/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vostride
- group: docs
  title: ''
  type: Documentation
  url: https://heyclau.de/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://heyclau.de/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://heyclau.de/entry/agents/allways-agent-quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://heyclau.de/llms.txt
- group: auth
  href: https://artifacts.apis.io/heyclau-de/security/heyclau-de-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/heyclau-de-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/heyclau-de/security/heyclau-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heyclau-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heyclau.de/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://heyclau.de/.well-known/agent-skills/index.json
created: '2026-11-11'
description: HeyClaude is an unofficial community‑built directory for Claude Code. It lets users search, compare and inspect trust on Claude MCP servers, agents, skills, hooks, commands, tools and collections. The site aggregates open‑source resources, provides browsing, trending lists and a searchable API catalog, and serves as a hub for the Claude developer ecosystem.
image: https://heyclau.de/apple-touch-icon.png
json_schemas:
- name: RegistryFeedResponse
  property_count: 15
  slug: heyclau-de-registry-feed-response
- name: RegistryTrendingResponse
  property_count: 8
  slug: heyclau-de-registry-trending-response
jsonld:
- class_count: 6
  name: Heyclau De Context
  property_count: 81
  slug: heyclau-de-context
layout: provider
modified: '2026-11-11'
name: HeyClaude
nav: Providers
network: true
overview: 'HeyClaude publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Admin API, Commercial API, Distribution API, and 6 more. Tagged areas include Directory, Claude, Artificial Intelligence, Community, and Open Source.


  The HeyClaude catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HeyClaude''s developer surface includes sandbox, pricing, documentation, changelog, getting-started guide, API reference, and 25 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: HeyClaude API Rules
  rule_count: 40
  severity_counts:
    error: 31
    hint: 0
    info: 4
    warn: 5
  slug: heyclau-de-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 15.1
      score: 21.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 42.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.09
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 58.7
    developer_ergonomics: 48.1
    discoverability: 76.8
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: domain-security
  name: HeyClaude Domain Security
  slug: heyclau-de-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: HeyClaude Vulnerability Disclosure
  slug: heyclau-de-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: heyclau-de
tags:
- Directory
- Claude
- Artificial Intelligence
- Community
- Open Source
- Tools
website: https://heyclau.de/
---
