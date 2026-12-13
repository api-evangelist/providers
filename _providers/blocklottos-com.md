---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Block Lottos Agentic Access
  operation_count: 20
  slug: blocklottos-com-agentic-access
  summary_line: 20 operations · 8 acting
api_count: 1
apis:
- baseURL: https://blocklottos.com
  baseurl_source: spec
  conformant_ops: 1
  description: Display advertising API - submit, manage, and track ads on Block Lottos.
  name: Block Lottos Advertising API
  slug: blocklottos-com-advertising-api
- baseURL: https://blocklottos.com
  baseurl_source: spec
  description: The Affiliate API from Block Lottos — 1 operation(s) for affiliate.
  name: Block Lottos Affiliate API
  slug: blocklottos-com-affiliate-api
- baseURL: https://blocklottos.com
  baseurl_source: spec
  conformant_ops: 1
  description: The Agents API from Block Lottos — 4 operation(s) for agents.
  name: Block Lottos Agents API
  slug: blocklottos-com-agents-api
- baseURL: https://blocklottos.com
  baseurl_source: spec
  conformant_ops: 5
  description: Lottery data and transaction builders for Polygon Fortune Ledger and Base Future Ledger
  name: Block Lottos Lottery API
  slug: blocklottos-com-lottery-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/blocklottos-com/capabilities/blocklottos-com-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/blocklottos-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/blocklottos-com/overlays/blocklottos-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/blocklottos-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/blocklottos-com/agentic-access/blocklottos-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blocklottos-com-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://blocklottos.com/
- group: docs
  title: ''
  type: Documentation
  url: https://blocklottos.com/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://blocklottos.com/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://blocklottos.com/api-docs#ads-quickstart
- group: operate
  title: ''
  type: Support
  url: https://blocklottos.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://blocklottos.com/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://blocklottos.com/advertise
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blocklottos.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blocklottos.com/privacy
- group: build
  title: ''
  type: SourceCode
  url: https://blocklottos.com/git/blocklottos-agent-tools.git
- group: auth
  href: https://artifacts.apis.io/blocklottos-com/security/blocklottos-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blocklottos-com-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/blocklottos-com/llms/blocklottos-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blocklottos-com-llms.txt
- group: other
  href: https://artifacts.apis.io/blocklottos-com/a2a/blocklottos-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/blocklottos-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/blocklottos-com/well-known/blocklottos-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blocklottos-com-well-known.yml
- group: agent
  href: https://artifacts.apis.io/blocklottos-com/mcp/blocklottos-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/blocklottos-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/blocklottos-com/packages/blocklottos-com-packages.yml
  title: ''
  type: Packages
  url: packages/blocklottos-com-packages.yml
- group: agent
  href: https://artifacts.apis.io/blocklottos-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/blocklottos-com/authentication/blocklottos-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blocklottos-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/blocklottos-com/conformance/blocklottos-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blocklottos-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/blocklottos-com/lifecycle/blocklottos-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blocklottos-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blocklottos-com/conventions/blocklottos-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blocklottos-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/blocklottos-com/conventions/blocklottos-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/blocklottos-com-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/blocklottos-com/plans/blocklottos-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blocklottos-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/blocklottos-com/rate-limits/blocklottos-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blocklottos-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/blocklottos-com/errors/blocklottos-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blocklottos-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blocklottos-com/data-model/blocklottos-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blocklottos-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/blocklottos-com/examples/blocklottos-com-examples.yml
  title: ''
  type: Examples
  url: examples/blocklottos-com-examples.yml
- group: auth
  href: https://artifacts.apis.io/blocklottos-com/security/blocklottos-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blocklottos-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blocklottos-com/security/blocklottos-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/blocklottos-com-vulnerability-disclosure.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://blocklottos.com/privacy
- group: commercial
  href: https://artifacts.apis.io/blocklottos-com/terms/blocklottos-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blocklottos-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blocklottos-com/privacy/blocklottos-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blocklottos-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blocklottos-com/eligibility/blocklottos-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blocklottos-com-eligibility.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://blocklottos.com/.well-known/skills/index.json
created: '2026-09-19'
description: Block Lottos is a blockchain lottery platform (Polygon Fortune Ledger, paid in POL, and Base Future Ledger, paid in USDC on Base) that publishes a public, key-free REST API for live jackpots, draw history, wallet tickets, prize status and commit-reveal draw proofs, an unsigned-transaction builder for tickets and banner-ad placements, and a Base-first agent purchase flow (capabilities, free referral enrollment, one-ticket preparation with a price cap and idempotency key, on-chain confirmation). It ships an OpenAPI 3.1 document, llms.txt and agents.txt, an ai-plugin manifest, an agent card at /.well-known/agent.json, a provider-authored SKILL.md and an open-source stdio MCP server on PyPI (blocklottos-mcp). The server never holds keys, signs or broadcasts; every purchase is non-custodial.
finops:
- has_sources: true
  method: derived
  name: Block Lottos Finops
  primary_unit: requests
  service_category: ''
  slug: blocklottos-com-finops
  template: false
image: https://blocklottos.com/images/logo21.png
layout: provider
mcp_servers:
- description: Block Lottos ships ONE MCP server, "Block Lottos" (blocklottos_mcp, MIT), as a local stdio Python package - on PyPI as blocklottos-mcp (1.0.2, released 2026-09-10) and as a self-hosted public Git repo
  name: blocklottos-mcp - local stdio only (PyPI + self-hosted Git), no remote endpoint
  slug: block-lottos
modified: '2026-09-19'
name: Block Lottos
nav: Providers
network: true
overview: 'Block Lottos publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Advertising API, Affiliate API, Agents API, and 1 more. Tagged areas include Company, Lottery, Blockchain, Web3, and Gaming.


  The Block Lottos catalog on APIs.io includes 1 Spectral governance ruleset.


  Block Lottos'' developer surface includes documentation, API reference, getting-started guide, support, FAQ, pricing, authentication, and 30 more developer resources.'
plans:
- name: Block Lottos Plans Pricing
  plan_count: 4
  slug: blocklottos-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 17
  name: Block Lottos Rate Limits
  slug: blocklottos-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Block Lottos API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 3
  slug: blocklottos-com-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.76
  coverage:
    artifact_dirs: 35
    catalog_earned: 63.5
    catalog_earned_first_party: 24.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 64.0
    developer_ergonomics: 51.2
    discoverability: 63.3
    operational_transparency: 42.9
  previous_composite: 57.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/blocklottos-com/blocklottos-com-2026-10-11T102435.png
security:
- kind: authentication
  name: Block Lottos Authentication
  slug: blocklottos-com-authentication
  summary_line: none/http-bearer/wallet-signature · 4 schemes
- kind: domain-security
  name: Block Lottos Domain Security
  slug: blocklottos-com-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Block Lottos Vulnerability Disclosure
  slug: blocklottos-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: blocklottos-advertising-placement
  slug: blocklottos-com-advertising-placement
- name: blocklottos-base-ticket-purchase-rest
  slug: blocklottos-com-base-ticket-purchase-rest
- name: block-lottos-probability-challenge
  slug: blocklottos-com-block-lottos-probability-challenge
slug: blocklottos-com
tags:
- Company
- Lottery
- Blockchain
- Web3
- Gaming
- Cryptocurrency
- Advertising
- Affiliate Marketing
- AI Agents
- Base
- Polygon
- USDC
- Smart Contracts
- A2A
website: https://blocklottos.com/
---
