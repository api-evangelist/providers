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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: HEY Research Lab Agentic Access
  operation_count: 59
  slug: heyresearch-xyz-agentic-access
  summary_line: 59 operations · 1 acting
api_count: 1
apis:
- baseURL: https://heyresearch.xyz
  baseurl_source: declared
  description: 'Machine interfaces: the agent contract (AgentIntelligenceResponse v1), A2A and agent research receipts.'
  name: HEY Research Lab Agents API
  slug: heyresearch-xyz-agents-api
- baseURL: https://heyresearch.xyz
  baseurl_source: declared
  description: Contracts as research entities.
  name: HEY Research Lab Contracts API
  slug: heyresearch-xyz-contracts-api
- baseURL: https://heyresearch.xyz
  baseurl_source: declared
  description: Typed evidence ids resolved to receipts, and the change ledger.
  name: HEY Research Lab Evidence API
  slug: heyresearch-xyz-evidence-api
- baseURL: https://heyresearch.xyz
  baseurl_source: declared
  description: $HEY, researched like any other token.
  name: HEY Research Lab Hey API
  slug: heyresearch-xyz-hey-api
- baseURL: https://heyresearch.xyz
  baseurl_source: declared
  description: 'Market context only. Market figures (price, valuation, liquidity, volume) never feed activity status, Build Momentum or the Radar. The Discovery Gap is the one place market attention enters: it compar'
  name: HEY Research Lab Market API
  slug: heyresearch-xyz-market-api
- baseURL: https://heyresearch.xyz
  baseurl_source: declared
  description: Builder intelligence for another product, in one call by contract. Carry `project_link` wherever you render it.
  name: HEY Research Lab Partners API
  slug: heyresearch-xyz-partners-api
- baseURL: https://heyresearch.xyz
  baseurl_source: declared
  description: Find and read published projects. A token is not a project; an unpublished record is not researched.
  name: HEY Research Lab Projects API
  slug: heyresearch-xyz-projects-api
- baseURL: https://heyresearch.xyz
  baseurl_source: declared
  description: 'One project in depth: snapshot, coverage, explain, timeline, history, diff.'
  name: HEY Research Lab Research API
  slug: heyresearch-xyz-research-api
- baseURL: https://heyresearch.xyz
  baseurl_source: declared
  description: HEY's own freshness.
  name: HEY Research Lab Status API
  slug: heyresearch-xyz-status-api
artifact_total: 23
asyncapis:
- description: ''
  name: Heyresearch Xyz Webhooks
  slug: heyresearch-xyz-webhooks
common:
- group: other
  href: https://artifacts.apis.io/heyresearch-xyz/capabilities/heyresearch-xyz-capability-edges.yml
  title: HEY Research Lab Business Capability Map
  type: CapabilityMap
  url: capabilities/heyresearch-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/heyresearch-xyz/agentic-access/heyresearch-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/heyresearch-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/heyresearch-xyz/rules/heyresearch-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/heyresearch-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/heyresearch-xyz/json-ld/heyresearch-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/heyresearch-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/heyresearch-xyz/vocabulary/heyresearch-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/heyresearch-xyz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/heyresearch-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/heyresearch-xyz/asyncapi/heyresearch-xyz-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/heyresearch-xyz-webhooks.yml
- group: design
  href: https://artifacts.apis.io/heyresearch-xyz/data-model/heyresearch-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/heyresearch-xyz-data-model.yml
- group: operate
  href: https://artifacts.apis.io/heyresearch-xyz/changelog/heyresearch-xyz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/heyresearch-xyz-changelog.yml
- group: auth
  href: https://artifacts.apis.io/heyresearch-xyz/security/heyresearch-xyz-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/heyresearch-xyz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/heyresearch-xyz/authentication/heyresearch-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/heyresearch-xyz-authentication.yml
- group: design
  href: https://artifacts.apis.io/heyresearch-xyz/errors/heyresearch-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/heyresearch-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/heyresearch-xyz/conformance/heyresearch-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heyresearch-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heyresearch-xyz/llms/heyresearch-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heyresearch-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/heyresearch-xyz/a2a/heyresearch-xyz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/heyresearch-xyz-a2a.yml
- group: auth
  href: https://artifacts.apis.io/heyresearch-xyz/well-known/heyresearch-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/heyresearch-xyz-security.txt
- group: agent
  href: https://artifacts.apis.io/heyresearch-xyz/well-known/heyresearch-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heyresearch-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/heyresearch-xyz/hosts/heyresearch-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heyresearch-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/heyresearch-xyz/vendors/heyresearch-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heyresearch-xyz-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heyresearch.xyz/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://heyresearch.xyz/status
- group: operate
  title: ''
  type: Roadmap
  url: https://heyresearch.xyz/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heyresearch.xyz/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://heyresearch.xyz/developers/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://heyresearch.xyz/developers
- group: auth
  href: https://artifacts.apis.io/heyresearch-xyz/security/heyresearch-xyz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/heyresearch-xyz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/heyresearch-xyz/security/heyresearch-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heyresearch-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heyresearch.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://heyresearch.xyz/docs
- group: docs
  title: ''
  type: APIReference
  url: https://heyresearch.xyz/docs/public-api
created: '2026-11-11'
description: HEY Research Lab provides a public record of building on the Robinhood Chain, offering tools, data, and APIs for developers to explore projects, builders, narratives, and ship updates. The platform includes documentation, MCP AI agents, and integration guides for decentralized finance applications, aiming to foster transparency and collaboration in the blockchain ecosystem.
image: https://heyresearch.xyz/og/surface/home
json_schemas:
- name: AgentIntelligenceResponse
  property_count: 23
  slug: heyresearch-xyz-agent-intelligence-response
- name: PartnerBuilderCard
  property_count: 31
  slug: heyresearch-xyz-partner-builder-card
- name: ProjectDetail
  property_count: 52
  slug: heyresearch-xyz-project-detail
- name: ProjectSnapshot
  property_count: 22
  slug: heyresearch-xyz-project-snapshot
- name: ScanCard
  property_count: 0
  slug: heyresearch-xyz-scan-card
- name: TokenLookup
  property_count: 8
  slug: heyresearch-xyz-token-lookup
jsonld:
- class_count: 30
  name: Heyresearch Xyz Context
  property_count: 246
  slug: heyresearch-xyz-context
layout: provider
modified: '2026-11-11'
name: HEY Research Lab
nav: Providers
network: true
overview: 'HEY Research Lab publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agents API, Contracts API, Evidence API, and 6 more. Tagged areas include Blockchain, Data, Decentralized Finance, and Community.


  The HEY Research Lab catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  HEY Research Lab''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, and 25 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 121
  extends:
  - spectral:oas
  name: HEY Research Lab API Rules
  rule_count: 80
  severity_counts:
    error: 61
    hint: 0
    info: 3
    warn: 16
  slug: heyresearch-xyz-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.89
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 48.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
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
    score: 0.0
screenshot: https://apis.io/screenshots/heyresearch-xyz/heyresearch-xyz-2026-12-08T214535.png
security:
- kind: authentication
  name: HEY Research Lab Authentication
  slug: heyresearch-xyz-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: HEY Research Lab Domain Security
  slug: heyresearch-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HEY Research Lab Vulnerability Disclosure
  slug: heyresearch-xyz-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: heyresearch-xyz-get-agent-answer
  slug: heyresearch-xyz-get-agent-answer
  url: https://artifacts.apis.io/heyresearch-xyz/skills/heyresearch-xyz-get-agent-answer.md
slug: heyresearch-xyz
tags:
- Blockchain
- Data
- Decentralized Finance
- Community
website: https://heyresearch.xyz/
---
