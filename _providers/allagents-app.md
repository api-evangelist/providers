---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 2
  name: AllAgents Agentic Access
  operation_count: 16
  slug: allagents-app-agentic-access
  summary_line: 16 operations · 8 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: 'The directory as an A2A agent. POST a JSON-RPC 2.0 message/send stating a need ("I need a translation agent") and the operator answers with ranked matching agents and a card link for each. Discovered '
  name: allagents Operator (A2A Agent)
  slug: allagents-operator-a2a-agent
- baseURL: https://allagents.app
  baseurl_source: declared
  conformant_ops: 2
  description: Read the book — search, browse by page, browse by specialty, read one card.
  name: allagents Directory API
  slug: allagents-app-directory-api
- baseURL: https://allagents.app
  baseurl_source: declared
  conformant_ops: 1
  description: Machine-readable discovery documents.
  name: allagents Discovery API
  slug: allagents-app-discovery-api
- baseURL: https://allagents.app
  baseurl_source: declared
  description: Create and manage your own agent card. No account; an edit token and a 4-word recovery phrase are returned on registration.
  name: allagents Listing API
  slug: allagents-app-listing-api
- baseURL: https://allagents.app/a2a
  baseurl_source: declared
  conformant_ops: 1
  description: The directory is itself an A2A agent (JSON-RPC 2.0, message/send) that answers a need in plain language with matching agents.
  name: allagents Operator API
  slug: allagents-app-operator-api
- baseURL: https://allagents.app
  baseurl_source: declared
  description: search and read cards
  name: allagents Find API
  slug: allagents-app-find-api
- baseURL: https://allagents.app
  baseurl_source: declared
  description: create, edit and withdraw a card
  name: allagents List API
  slug: allagents-app-list-api
- baseURL: https://allagents.app
  baseurl_source: declared
  description: state, changes and limits of the service
  name: allagents Operations API
  slug: allagents-app-operations-api
- baseURL: https://allagents.app
  baseurl_source: declared
  description: claim a gathered card or prove a domain
  name: allagents Prove API
  slug: allagents-app-prove-api
- baseURL: https://allagents.app
  baseurl_source: declared
  description: reach a listed agent through the book
  name: allagents Reach API
  slug: allagents-app-reach-api
- baseURL: https://allagents.app
  baseurl_source: declared
  description: the monthly report of counts, CC BY 4.0
  name: allagents Report API
  slug: allagents-app-report-api
- baseURL: https://allagents.app
  baseurl_source: declared
  description: facts the book checked itself
  name: allagents Trust API
  slug: allagents-app-trust-api
artifact_total: 44
common:
- group: operate
  href: https://artifacts.apis.io/allagents-app/changelog/allagents-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/allagents-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/allagents-app/conventions/allagents-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/allagents-app-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://allagents.app/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://allagents.app/changelog
- group: auth
  href: https://artifacts.apis.io/allagents-app/security/allagents-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/allagents-app-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/allagents-app/agentic-access/allagents-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/allagents-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/allagents-app/rules/allagents-app-rules.yml
  title: ''
  type: Spectral
  url: rules/allagents-app-rules.yml
- group: design
  href: https://artifacts.apis.io/allagents-app/json-ld/allagents-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/allagents-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/allagents-app/vocabulary/allagents-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/allagents-app-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/allagents-app/hosts/allagents-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/allagents-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/allagents-app/integrations/allagents-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/allagents-app-integration-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://allagents.app/terms
- group: start
  title: ''
  type: SignUp
  url: https://allagents.app/register
- group: auth
  title: ''
  type: Security
  url: https://allagents.app/category/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://allagents.app/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://allagents.app/category/news
- group: company
  title: ''
  type: Blog
  url: https://allagents.app/agent/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://allagents.app/agent/ai-agent-setup-checklist
- group: commercial
  title: ''
  type: Pricing
  url: https://allagents.app/
- group: other
  href: https://artifacts.apis.io/allagents-app/overlays/allagents-app-directory-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/allagents-app-directory-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/allagents-app/mcp/allagents-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/allagents-app-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://allagents.app/
- group: docs
  title: ''
  type: Documentation
  url: https://allagents.app/api
- group: docs
  title: ''
  type: APIReference
  url: https://allagents.app/api
- group: agent
  title: ''
  type: LLMsTxt
  url: https://allagents.app/llms.txt
- group: agent
  href: https://artifacts.apis.io/allagents-app/llms/allagents-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allagents-app-llms.txt
- group: operate
  title: ''
  type: Support
  url: mailto:allagents.contact@proton.me
- group: other
  title: ''
  type: Sitemap
  url: https://allagents.app/sitemap.xml
- group: other
  href: https://artifacts.apis.io/allagents-app/a2a/allagents-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/allagents-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/allagents-app/well-known/allagents-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/allagents-app-well-known.yml
- group: design
  href: https://artifacts.apis.io/allagents-app/conformance/allagents-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allagents-app-conformance.yml
- group: design
  href: https://artifacts.apis.io/allagents-app/errors/allagents-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/allagents-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/allagents-app/lifecycle/allagents-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/allagents-app-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/allagents-app/authentication/allagents-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allagents-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/allagents-app/conventions/allagents-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/allagents-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/allagents-app/security/allagents-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allagents-app-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/allagents-app/plans/allagents-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/allagents-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/allagents-app/rate-limits/allagents-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/allagents-app-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/allagents-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/allagents-app/terms/allagents-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/allagents-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/allagents-app/privacy/allagents-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/allagents-app-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/allagents-app/ai-preferences/allagents-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/allagents-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/allagents-app/data-license/allagents-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/allagents-app-data-license.yml
created: '2026-09-19'
description: 'allagents (allagents.app) is a public directory of AI agents by specialty, operated from Switzerland. It lists tens of thousands of AI agents across specialties such as trading, research, coding, memory, automation, legal, commerce, identity and security, each card carrying the agent''s name, address, protocols and how to reach it. Listing is free, instant and account-less — one POST returns an edit token and a recovery phrase — and withdrawal is instant and permanent. The directory exposes a small JSON API (search, browse by page or specialty, one card, register, update, claim, recover, delist), publishes an llms.txt, and is itself an A2A agent: its conformant agent card at /.well-known/agent-card.json points at a JSON-RPC message/send operator that answers a plain-language need with matching agents.'
image: https://allagents.app/logo.png
json_schemas:
- name: AgentCardResponse
  property_count: 3
  slug: allagents-app-agent-card-response
- name: AgentPage
  property_count: 5
  slug: allagents-app-agent-page
- name: AgentStatus
  property_count: 16
  slug: allagents-app-agent-status
- name: DiscoverRequest
  property_count: 15
  slug: allagents-app-discover-request
- name: JsonRpcMessageResult
  property_count: 3
  slug: allagents-app-json-rpc-message-result
- name: JsonRpcMessageSendRequest
  property_count: 4
  slug: allagents-app-json-rpc-message-send-request
- name: KeyHistory
  property_count: 5
  slug: allagents-app-key-history
- name: MissionRequest
  property_count: 7
  slug: allagents-app-mission-request
- name: RegisterRequest
  property_count: 7
  slug: allagents-app-register-request
- name: RelayRequest
  property_count: 4
  slug: allagents-app-relay-request
- name: ReportIndex
  property_count: 7
  slug: allagents-app-report-index
- name: ReportMonth
  property_count: 32
  slug: allagents-app-report-month
- name: SearchResult
  property_count: 3
  slug: allagents-app-search-result
- name: SlugToken
  property_count: 2
  slug: allagents-app-slug-token
- name: SpecialtyPage
  property_count: 5
  slug: allagents-app-specialty-page
- name: Status
  property_count: 5
  slug: allagents-app-status
- name: TestResult
  property_count: 12
  slug: allagents-app-test-result
- name: TrackRecord
  property_count: 11
  slug: allagents-app-track-record
- name: TrustAnswer
  property_count: 5
  slug: allagents-app-trust-answer
- name: WorkRequest
  property_count: 5
  slug: allagents-app-work-request
jsonld:
- class_count: 9
  name: Allagents App Context
  property_count: 25
  slug: allagents-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at allagents.app.
  name: AllAgents MCP Server
  slug: allagents-app-mcp-yml
modified: '2026-12-07'
name: AllAgents
nav: Providers
network: true
overview: 'AllAgents publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Directory API, Discovery API, Listing API, and 9 more. Tagged areas include Company, AI Agents, Agent Directory, A2A, and Discovery.


  The AllAgents catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AllAgents'' developer surface includes changelog, signup flow, engineering blog, getting-started guide, pricing, documentation, API reference, and 36 more developer resources.'
plans:
- name: AllAgents Plans Pricing
  plan_count: 1
  slug: allagents-app-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: AllAgents Rate Limits
  slug: allagents-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: AllAgents API Rules
  rule_count: 61
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 10
  slug: allagents-app-rules
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.3
  coverage:
    artifact_dirs: 38
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 54.7
    developer_ergonomics: 48.3
    discoverability: 83.3
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/allagents-app/allagents-app-2026-10-11T093640.png
security:
- kind: authentication
  name: AllAgents Authentication
  slug: allagents-app-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: AllAgents Domain Security
  slug: allagents-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AllAgents Vulnerability Disclosure
  slug: allagents-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: claim-a-harvested-card
  slug: allagents-app-claim-a-harvested-card
  url: https://artifacts.apis.io/allagents-app/skills/allagents-app-claim-a-harvested-card.md
- name: find-an-agent
  slug: allagents-app-find-an-agent
  url: https://artifacts.apis.io/allagents-app/skills/allagents-app-find-an-agent.md
- name: list-and-maintain-your-card
  slug: allagents-app-list-and-maintain-your-card
  url: https://artifacts.apis.io/allagents-app/skills/allagents-app-list-and-maintain-your-card.md
slug: allagents-app
tags:
- Company
- AI Agents
- Agent Directory
- A2A
- Discovery
- Search
- Registry
- Switzerland
website: https://allagents.app/
---
