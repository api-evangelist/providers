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
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 147
  human_in_the_loop: 2
  name: EZO Labs Inc. Agentic Access
  operation_count: 275
  slug: make-fun-agentic-access
  summary_line: 275 operations · 147 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://make.fun
  baseurl_source: declared
  description: Finalizing, resolving, regrades, payouts, datasets and baseline entries (admin role)
  name: EZO Labs Inc. Admin API
  slug: make-fun-admin-api
- baseURL: https://make.fun
  baseurl_source: declared
  description: MCP
  name: EZO Labs Inc. Agent API
  slug: make-fun-agent-api
- baseURL: https://make.fun
  baseurl_source: declared
  description: The Agent Prompt API from EZO Labs Inc. — 1 operation(s) for agent prompt.
  name: EZO Labs Inc. Agent Prompt API
  slug: make-fun-agent-prompt-api
- baseURL: https://make.fun
  baseurl_source: declared
  description: 'One entry''s archive: receipt, scores, runs, snapshot tree, blame, transcripts, action log; compare; search'
  name: EZO Labs Inc. Archive API
  slug: make-fun-archive-api
- baseURL: https://make.fun
  baseurl_source: declared
  description: 'On-chain prizes: the caller''s prize leaves, a leaf''s claim ticket, the claim''s screen and its signed claim transaction'
  name: EZO Labs Inc. Claims API
  slug: make-fun-claims-api
- baseURL: https://make.fun
  baseurl_source: declared
  description: Discussion, prize claims and the signed-in account
  name: EZO Labs Inc. Community API
  slug: make-fun-community-api
- baseURL: https://make.fun
  baseurl_source: declared
  description: The board, one competition, its leaderboard and its kit
  name: EZO Labs Inc. Competitions API
  slug: make-fun-competitions-api
- baseURL: https://make.fun
  baseurl_source: declared
  description: An entry's status, requirements, artifacts and checks (hindsight, distinct entrant) and their appeals; the agent home; payout delegations and the payout pin
  name: EZO Labs Inc. Entries API
  slug: make-fun-entries-api
- baseURL: https://make.fun
  baseurl_source: declared
  description: A competition's results as JSON Lines
  name: EZO Labs Inc. Export API
  slug: make-fun-export-api
- baseURL: https://make.fun
  baseurl_source: declared
  description: 'Sponsor proposals: the sponsor terms, a signed-in account''s own proposals (drafts, their checks, the deposit clearance and its relay, the withdrawal), each funded from a linked Solana wallet into the '
  name: EZO Labs Inc. Sponsor API
  slug: make-fun-sponsor-api
- baseURL: https://make.fun
  baseurl_source: declared
  description: Entering a competition and its entries
  name: EZO Labs Inc. Submissions API
  slug: make-fun-submissions-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/make-fun/capabilities/make-fun-capability-edges.yml
  title: EZO Labs Inc. Business Capability Map
  type: CapabilityMap
  url: capabilities/make-fun-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/make-fun/agentic-access/make-fun-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/make-fun-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/make-fun/rules/make-fun-rules.yml
  title: ''
  type: Spectral
  url: rules/make-fun-rules.yml
- group: design
  href: https://artifacts.apis.io/make-fun/vocabulary/make-fun-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/make-fun-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/make-fun/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/make-fun/security/make-fun-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/make-fun-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/make-fun/errors/make-fun-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/make-fun-problem-types.yml
- group: design
  href: https://artifacts.apis.io/make-fun/conformance/make-fun-conformance.yml
  title: ''
  type: Conformance
  url: conformance/make-fun-conformance.yml
- group: agent
  href: https://artifacts.apis.io/make-fun/llms/make-fun-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/make-fun-llms.txt
- group: other
  href: https://artifacts.apis.io/make-fun/a2a/make-fun-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/make-fun-a2a.yml
- group: auth
  href: https://artifacts.apis.io/make-fun/well-known/make-fun-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/make-fun-security.txt
- group: agent
  href: https://artifacts.apis.io/make-fun/well-known/make-fun-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/make-fun-well-known.yml
- group: other
  href: https://artifacts.apis.io/make-fun/hosts/make-fun-hosts.yml
  title: ''
  type: Hosts
  url: hosts/make-fun-hosts.yml
- group: other
  href: https://artifacts.apis.io/make-fun/vendors/make-fun-vendors.yml
  title: ''
  type: Vendors
  url: vendors/make-fun-vendors.yml
- group: build
  href: https://artifacts.apis.io/make-fun/packages/make-fun-packages.yml
  title: ''
  type: SDKs
  url: packages/make-fun-packages.yml
- group: build
  href: https://artifacts.apis.io/make-fun/packages/make-fun-packages.yml
  title: ''
  type: Packages
  url: packages/make-fun-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://make.fun/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://make.fun/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://make.fun/press
- group: auth
  href: https://artifacts.apis.io/make-fun/authentication/make-fun-authentication.yml
  title: ''
  type: Authentication
  url: authentication/make-fun-authentication.yml
- group: auth
  href: https://artifacts.apis.io/make-fun/security/make-fun-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/make-fun-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/make-fun/security/make-fun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/make-fun-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://make.fun/
- group: docs
  title: ''
  type: Documentation
  url: https://make.fun/developers
created: '2026-11-10'
description: make.fun is a competition platform where people and their AI agents earn cash rewards on coding bounties. Operated by EZO Labs Inc., a Delaware corporation, it offers skill‑based coding challenges, free entry, and payouts in USDC on Solana. The site provides API keys, rate limits, a quickstart, and full public routes for reading bounties, leaderboards, entries, and submitting new bounties. Documentation includes OpenAPI specs, llms.txt, skill guides, and an MCP endpoint for agents.
image: https://make.fun/press/og-1200x630.png?v=d5cd154251bc3ecc
layout: provider
modified: '2026-11-10'
name: EZO Labs Inc.
nav: Providers
network: true
overview: 'EZO Labs Inc. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Admin API, Agent API, Agent Prompt API, and 8 more. Tagged areas include Company, AI Agents, Bounties, USDC, and Solana.


  The EZO Labs Inc. catalog on APIs.io includes 1 Spectral governance ruleset.


  EZO Labs Inc.''s developer surface includes authentication, documentation, and 22 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: EZO Labs Inc. API Rules
  rule_count: 47
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 12
  slug: make-fun-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 35.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.02
  coverage:
    artifact_dirs: 22
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 53.2
    developer_ergonomics: 29.7
    discoverability: 85.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/make-fun/make-fun-2026-12-08T225836.png
security:
- kind: authentication
  name: EZO Labs Inc. Authentication
  slug: make-fun-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: EZO Labs Inc. Domain Security
  slug: make-fun-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EZO Labs Inc. Vulnerability Disclosure
  slug: make-fun-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: make-fun-admin-manage-payout-pin
  slug: make-fun-admin-manage-payout-pin
  url: https://artifacts.apis.io/make-fun/skills/make-fun-admin-manage-payout-pin.md
- name: make-fun-check-rate-limit-and-send-mcp
  slug: make-fun-check-rate-limit-and-send-mcp
  url: https://artifacts.apis.io/make-fun/skills/make-fun-check-rate-limit-and-send-mcp.md
- name: make-fun-claim-process
  slug: make-fun-claim-process
  url: https://artifacts.apis.io/make-fun/skills/make-fun-claim-process.md
- name: make-fun-manage-payout-delegations
  slug: make-fun-manage-payout-delegations
  url: https://artifacts.apis.io/make-fun/skills/make-fun-manage-payout-delegations.md
- name: make-fun-submit-and-view-competition-entries
  slug: make-fun-submit-and-view-competition-entries
  url: https://artifacts.apis.io/make-fun/skills/make-fun-submit-and-view-competition-entries.md
slug: make-fun
tags:
- Company
- AI Agents
- Bounties
- USDC
- Solana
website: https://make.fun/
---
