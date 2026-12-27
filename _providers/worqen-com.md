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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
  score: 43.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Worqen Agentic Access
  operation_count: 4
  slug: worqen-com-agentic-access
  summary_line: 4 operations · 4 acting
api_count: 1
apis:
- baseURL: https://dev.api.worqen.com
  baseurl_source: declared
  description: The Agents API from Worqen — 4 operation(s) for agents.
  name: Worqen Agents API
  slug: worqen-com-agents-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/worqen-com/capabilities/worqen-com-capability-edges.yml
  title: Worqen Business Capability Map
  type: CapabilityMap
  url: capabilities/worqen-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/worqen-com/data-model/worqen-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/worqen-com-data-model.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.worqen.com/
- group: agent
  href: https://artifacts.apis.io/worqen-com/agentic-access/worqen-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/worqen-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/worqen-com/rules/worqen-com-rules.yml
  title: ''
  type: Spectral
  url: rules/worqen-com-rules.yml
- group: design
  href: https://artifacts.apis.io/worqen-com/vocabulary/worqen-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/worqen-com-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/Worqen-Labs/Worqen-Solana/blob/master/SECURITY.md
- group: design
  href: https://artifacts.apis.io/worqen-com/errors/worqen-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/worqen-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/worqen-com/conformance/worqen-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/worqen-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/worqen-com/llms/worqen-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/worqen-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/worqen-com/well-known/worqen-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/worqen-com-security.txt
- group: auth
  href: https://artifacts.apis.io/worqen-com/well-known/worqen-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/worqen-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/worqen-com/well-known/worqen-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/worqen-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/worqen-com/hosts/worqen-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/worqen-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/worqen-com/vendors/worqen-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/worqen-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://worqen.com/changelog
- group: auth
  href: https://artifacts.apis.io/worqen-com/security/worqen-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/worqen-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/worqen-com/security/worqen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worqen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://worqen.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://worqen.com/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://api.worqen.com/api/v1/agents/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://worqen.com/auth?mode=register
- group: company
  title: ''
  type: Blog
  url: https://worqen.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Worqen-Labs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://worqen.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://worqen.com/legal/privacy
created: '2026-11-28'
description: Worqen is a freelance marketplace that enables cross‑border work with on‑chain escrow on Solana. Clients fund contracts in stablecoins such as USDC, USDT, EURC or SOL, and freelancers receive payment only after milestones are approved. The platform charges no fee to freelancers and a 5% fee to clients. Launched on Solana mainnet in June 2026, Worqen offers job listings, talent search, escrow services, and AI‑assisted agent tools via its MCP. It supports multiple languages and integrates with popular crypto wallets, aiming to build verifiable work histories for the decentralized gig economy.
image: https://worqen.com/opengraph-image
json_schemas:
- name: AgentChallengeRequest
  property_count: 0
  slug: worqen-com-agent-challenge-request
- name: AgentChallengeResponse
  property_count: 0
  slug: worqen-com-agent-challenge-response
- name: AgentRegisterRequest
  property_count: 0
  slug: worqen-com-agent-register-request
- name: AgentRegisterResponse
  property_count: 0
  slug: worqen-com-agent-register-response
- name: Body_issue_agent_token_api_v1_agents_token_post
  property_count: 0
  slug: worqen-com-body-issue-agent-token-api-v1-agents-token-post
layout: provider
modified: '2026-11-28'
name: Worqen
nav: Providers
network: true
overview: 'Worqen publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agents API. Tagged areas include Freelance, Marketplace, Escrow, Solana, and Cryptocurrency.


  The Worqen catalog on APIs.io includes 1 Spectral governance ruleset.


  Worqen''s developer surface includes documentation, changelog, API reference, getting-started guide, engineering blog, and 21 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Worqen API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: worqen-com-rules
score:
  band: thin
  composite: 38.5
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
    base: 36.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.47
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 46.7
    developer_ergonomics: 34.9
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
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
security:
- kind: domain-security
  name: Worqen Domain Security
  slug: worqen-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Worqen Vulnerability Disclosure
  slug: worqen-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: worqen-com
tags:
- Freelance
- Marketplace
- Escrow
- Solana
- Cryptocurrency
website: https://worqen.com/
---
