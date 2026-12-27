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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: AgentSIM Agentic Access
  operation_count: 13
  slug: agentsim-dev-agentic-access
  summary_line: 13 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.agentsim.dev/v1
  baseurl_source: declared
  description: The Agents API from AgentSIM — 1 operation(s) for agents.
  name: AgentSIM Agents API
  slug: agentsim-dev-agents-api
- baseURL: https://api.agentsim.dev/v1
  baseurl_source: declared
  description: The Browser Access API from AgentSIM — 3 operation(s) for browser access.
  name: AgentSIM Browser Access API
  slug: agentsim-dev-browser-access-api
- baseURL: https://api.agentsim.dev/v1
  baseurl_source: declared
  description: The Sessions API from AgentSIM — 5 operation(s) for sessions.
  name: AgentSIM Sessions API
  slug: agentsim-dev-sessions-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/agentsim-dev/capabilities/agentsim-dev-capability-edges.yml
  title: AgentSIM Business Capability Map
  type: CapabilityMap
  url: capabilities/agentsim-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/agentsim-dev/agentic-access/agentsim-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentsim-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/agentsim-dev/rules/agentsim-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/agentsim-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/agentsim-dev/json-ld/agentsim-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentsim-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentsim-dev/vocabulary/agentsim-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentsim-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentsim-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentsim-dev/data-model/agentsim-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentsim-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/agentsim-dev/changelog/agentsim-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agentsim-dev-changelog.yml
- group: auth
  href: https://artifacts.apis.io/agentsim-dev/security/agentsim-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/agentsim-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentsim-dev/authentication/agentsim-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentsim-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentsim-dev/errors/agentsim-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentsim-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentsim-dev/conformance/agentsim-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentsim-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentsim-dev/llms/agentsim-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentsim-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/agentsim-dev/a2a/agentsim-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentsim-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/agentsim-dev/mcp/agentsim-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentsim-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/agentsim-dev/well-known/agentsim-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentsim-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/agentsim-dev/well-known/agentsim-dev-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentsim-dev-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/agentsim-dev/well-known/agentsim-dev-console-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentsim-dev-console-security.txt
- group: agent
  href: https://artifacts.apis.io/agentsim-dev/well-known/agentsim-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentsim-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentsim-dev/hosts/agentsim-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentsim-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentsim-dev/vendors/agentsim-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentsim-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/agentsim-dev/packages/agentsim-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/agentsim-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/agentsim-dev/packages/agentsim-dev-packages.yml
  title: ''
  type: Packages
  url: packages/agentsim-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentsim.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentsim.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agentsimdev
- group: operate
  title: ''
  type: ChangeLog
  url: https://agentsim.dev/changelog
- group: company
  title: ''
  type: Blog
  url: https://agentsim.dev/blog
- group: start
  title: ''
  type: SignUp
  url: https://console.agentsim.dev/sign-up
- group: docs
  title: ''
  type: APIReference
  url: https://docs.agentsim.dev/llms.txt
- group: auth
  href: https://artifacts.apis.io/agentsim-dev/security/agentsim-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentsim-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentsim-dev/security/agentsim-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentsim-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentsim.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agentsim.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agentsim.dev/quickstart
- group: commercial
  href: https://artifacts.apis.io/agentsim-dev/terms/agentsim-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentsim-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentsim-dev/privacy/agentsim-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentsim-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentsim-dev/eligibility/agentsim-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentsim-dev-eligibility.yml
created: '2026-11-01'
description: AgentSIM provides operational identity for agents hitting authentication walls. It lets you verify apps you own, run live SMS challenges, and return a code or safe stop into the agent workflow, enabling seamless integration of auth decisions into automated processes.
image: https://agentsim.dev/opengraph-image?2a28ea6a8fd47a32
json_schemas:
- name: BrowserConnection
  property_count: 8
  slug: agentsim-dev-browser-connection
- name: Session
  property_count: 8
  slug: agentsim-dev-session
jsonld:
- class_count: 3
  name: Agentsim Dev Context
  property_count: 16
  slug: agentsim-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.agentsim.dev requiring an API key.
  name: AgentSIM MCP Server
  slug: agentsim-dev-mcp-yml
modified: '2026-11-01'
name: AgentSIM
nav: Providers
network: true
overview: 'AgentSIM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agents API, Browser Access API, and Sessions API. Tagged areas include AgentSIM, Authentication, Identity, and Security.


  The AgentSIM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AgentSIM''s developer surface includes changelog, authentication, engineering blog, signup flow, API reference, documentation, getting-started guide, and 31 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: AgentSIM API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: agentsim-dev-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.57
  coverage:
    artifact_dirs: 37
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 64.8
    developer_ergonomics: 55.1
    discoverability: 76.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentsim-dev/agentsim-dev-2026-12-08T091844.png
security:
- kind: authentication
  name: AgentSIM Authentication
  slug: agentsim-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AgentSIM Domain Security
  slug: agentsim-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AgentSIM Vulnerability Disclosure
  slug: agentsim-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: agentsim
  slug: agentsim-dev-agentsim
  url: https://artifacts.apis.io/agentsim-dev/skills/agentsim-dev-agentsim.md
slug: agentsim-dev
tags:
- AgentSIM
- Authentication
- Identity
- Security
website: https://agentsim.dev/
---
