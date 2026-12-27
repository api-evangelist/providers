---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Kviria Agentic Access
  operation_count: 3
  slug: kviria-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.kviria.com
  baseurl_source: declared
  description: The Account API from Kviria — 1 operation(s) for account.
  name: Kviria Account API
  slug: kviria-com-account-api
- baseURL: https://api.kviria.com
  baseurl_source: declared
  description: The Agent API from Kviria — 1 operation(s) for agent.
  name: Kviria Agent API
  slug: kviria-com-agent-api
- baseURL: https://api.kviria.com
  baseurl_source: declared
  description: The Healthz API from Kviria — 1 operation(s) for healthz.
  name: Kviria Healthz API
  slug: kviria-com-healthz-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/kviria-com/capabilities/kviria-com-capability-edges.yml
  title: Kviria Business Capability Map
  type: CapabilityMap
  url: capabilities/kviria-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kviria-com/agentic-access/kviria-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kviria-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kviria-com/rules/kviria-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kviria-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kviria-com/json-ld/kviria-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kviria-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kviria-com/vocabulary/kviria-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kviria-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kviria-com/data-model/kviria-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kviria-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/kviria-com/changelog/kviria-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kviria-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/kviria-com/security/kviria-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kviria-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kviria-com/authentication/kviria-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kviria-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/kviria-com/errors/kviria-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kviria-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kviria-com/conformance/kviria-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kviria-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kviria-com/llms/kviria-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kviria-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kviria-com/a2a/kviria-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kviria-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/kviria-com/well-known/kviria-com-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kviria-com-status-security.txt
- group: auth
  href: https://artifacts.apis.io/kviria-com/well-known/kviria-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kviria-com-security.txt
- group: agent
  href: https://artifacts.apis.io/kviria-com/well-known/kviria-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kviria-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kviria-com/hosts/kviria-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kviria-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kviria-com/vendors/kviria-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kviria-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kviria.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kviria.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kviria.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kviria
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.kviria.com/changelog/october-17-2026
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kviria.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kviria.com/
- group: auth
  href: https://artifacts.apis.io/kviria-com/security/kviria-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kviria-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kviria-com/security/kviria-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kviria-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kviria.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://kviria.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.kviria.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.kviria.com/.well-known/skills/index.json
created: '2026-11-14'
description: Kviria provides location understanding services for AI agents, offering a beta API that translates natural language descriptions of places into precise geographic data. The platform emphasizes privacy, storing no position data beyond request processing, and aims to cover the contiguous United States with plans to expand. It offers low latency responses, free trial access, and integrates via MCP or direct HTTP calls, targeting developers building AI-driven location-aware applications.
image: https://kviria.com/og.webp
json_schemas:
- name: target
  property_count: 19
  slug: kviria-com-target
jsonld:
- class_count: 1
  name: Kviria Com Context
  property_count: 19
  slug: kviria-com-context
layout: provider
modified: '2026-11-14'
name: Kviria
nav: Providers
network: true
overview: 'Kviria publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Agent API, and Healthz API. Tagged areas include location understanding, AI Agents, and Privacy.


  The Kviria catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kviria''s developer surface includes changelog, authentication, getting-started guide, documentation, and 27 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Kviria API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: kviria-com-rules
scopes:
- name: Kviria Scopes
  scope_count: 0
  slug: kviria-com-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.17
  coverage:
    artifact_dirs: 26
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 59.7
    developer_ergonomics: 38.8
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 43.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kviria-com/kviria-com-2026-12-08T223839.png
security:
- kind: authentication
  name: Kviria Authentication
  slug: kviria-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Kviria Domain Security
  slug: kviria-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Kviria Vulnerability Disclosure
  slug: kviria-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kviria-com
tags:
- location understanding
- AI Agents
- Privacy
website: https://kviria.com/
---
