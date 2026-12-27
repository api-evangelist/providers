---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: StunList Agentic Access
  operation_count: 38
  slug: stunlist-com-agentic-access
  summary_line: 38 operations · 11 acting
api_count: 1
apis:
- description: 'Hosted Streamable HTTP MCP server (JSON-RPC 2.0, no auth) exposing StunList directory search, site grading, Stun Check, x402 preflight, placement ordering and referral tools; the same endpoint serves '
  name: StunList MCP Server
  slug: stunlist-mcp-server
- baseURL: https://stunlist.com
  baseurl_source: declared
  description: The Browse API from StunList, for browse.
  name: StunList Browse API
  slug: stunlist-com-browse-api
- baseURL: https://stunlist.com
  baseurl_source: declared
  description: The Checkout API from StunList, for checkout.
  name: StunList Checkout API
  slug: stunlist-com-checkout-api
- baseURL: https://stunlist.com
  baseurl_source: declared
  description: Recommend StunList to builders and earn USDC per paid placement.
  name: StunList Referrals API
  slug: stunlist-com-referrals-api
- baseURL: https://stunlist.com
  baseurl_source: declared
  description: The Submit API from StunList, for submit.
  name: StunList Submit API
  slug: stunlist-com-submit-api
- baseURL: https://stunlist.com
  baseurl_source: declared
  description: The Tools API from StunList, for tools.
  name: StunList Tools API
  slug: stunlist-com-tools-api
- baseURL: https://stunlist.com
  baseurl_source: declared
  description: Pay per call in USDC on Solana mainnet or Base mainnet (x402 v2, exact scheme, PayAI facilitator). Unpaid requests get HTTP 402 with a PAYMENT-REQUIRED header.
  name: StunList X402 API
  slug: stunlist-com-x402-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/stunlist-com/agentic-access/stunlist-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stunlist-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/stunlist-com/rate-limits/stunlist-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stunlist-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stunlist-com/plans/stunlist-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stunlist-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stunlist-com/rules/stunlist-com-rules.yml
  title: ''
  type: Spectral
  url: rules/stunlist-com-rules.yml
- group: design
  href: https://artifacts.apis.io/stunlist-com/json-ld/stunlist-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stunlist-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/stunlist-com/vocabulary/stunlist-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stunlist-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stunlist-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stunlist-com/data-model/stunlist-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stunlist-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/stunlist-com/conventions/stunlist-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stunlist-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/stunlist-com/security/stunlist-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/stunlist-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stunlist-com/authentication/stunlist-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stunlist-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/stunlist-com/lifecycle/stunlist-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stunlist-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stunlist-com/errors/stunlist-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stunlist-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stunlist-com/conformance/stunlist-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stunlist-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stunlist-com/llms/stunlist-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stunlist-com-llms.txt
- group: other
  href: https://artifacts.apis.io/stunlist-com/a2a/stunlist-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/stunlist-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/stunlist-com/mcp/stunlist-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/stunlist-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/stunlist-com/well-known/stunlist-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stunlist-com-security.txt
- group: agent
  href: https://artifacts.apis.io/stunlist-com/well-known/stunlist-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stunlist-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/stunlist-com/hosts/stunlist-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stunlist-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/stunlist-com/integrations/stunlist-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stunlist-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/stunlist-com/vendors/stunlist-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stunlist-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/stunlist-com/packages/stunlist-com-packages.yml
  title: ''
  type: SDKs
  url: packages/stunlist-com-packages.yml
- group: build
  href: https://artifacts.apis.io/stunlist-com/packages/stunlist-com-packages.yml
  title: ''
  type: Packages
  url: packages/stunlist-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://stunlist.com/status
- group: auth
  href: https://artifacts.apis.io/stunlist-com/security/stunlist-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stunlist-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stunlist-com/security/stunlist-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stunlist-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stunlist.com/
- group: docs
  title: ''
  type: Documentation
  url: https://stunlist.com/agents
- group: commercial
  title: ''
  type: Pricing
  url: https://stunlist.com/pricing.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stunlist.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stunlist.com/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://stunlist.com/privacy
created: '2026-12-23'
description: StunList is a hand-curated directory of websites and apps, operated by Veu Now LLC (New York), that screens every listing and sells paid placements. Its public, no-auth REST API and a hosted MCP server (which also answers A2A JSON-RPC) let agents browse listings, grade any website for AI-agent readiness, run Stun Check, preflight x402 payment terms before paying, and buy placements in SOL or USDC on Solana. Paid per-call checks settle over x402 in USDC on Base or Solana.
image: https://stunlist.com/icon-192.png
json_schemas:
- name: ListingInput
  property_count: 6
  slug: stunlist-com-listing-input
- name: Listing
  property_count: 13
  slug: stunlist-com-listing
- name: Order
  property_count: 24
  slug: stunlist-com-order
jsonld:
- class_count: 4
  name: Stunlist Com Context
  property_count: 40
  slug: stunlist-com-context
layout: provider
mcp_servers:
- description: 'Hosted Streamable HTTP MCP server (JSON-RPC 2.0, no auth) for StunList; the same endpoint also answers A2A JSON-RPC (message/send). initialize and tools/list were called anonymously on 2026-12-24 and '
  name: StunList MCP Server
  slug: stunlist
modified: '2026-12-24'
name: StunList
nav: Providers
network: true
overview: 'StunList publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Browse API, Checkout API, Referrals API, and 4 more. Tagged areas include Company, Directory, AI Agents, Agent Readiness, and MCP.


  The StunList catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StunList''s developer surface includes authentication, documentation, pricing, and 30 more developer resources.'
plans:
- name: StunList Plans Pricing
  plan_count: 14
  slug: stunlist-com-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: StunList Rate Limits
  slug: stunlist-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: StunList API Rules
  rule_count: 54
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 5
  slug: stunlist-com-rules
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 19.5
      score: 30.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 49.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.71
  coverage:
    artifact_dirs: 26
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 63.7
    developer_ergonomics: 34.9
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: StunList Authentication
  slug: stunlist-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: StunList Domain Security
  slug: stunlist-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: StunList Vulnerability Disclosure
  slug: stunlist-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: browse-directory
  slug: stunlist-com-browse-directory
  url: https://artifacts.apis.io/stunlist-com/skills/stunlist-com-browse-directory.md
- name: buy-a-placement
  slug: stunlist-com-buy-a-placement
  url: https://artifacts.apis.io/stunlist-com/skills/stunlist-com-buy-a-placement.md
- name: grade-a-website
  slug: stunlist-com-grade-a-website
  url: https://artifacts.apis.io/stunlist-com/skills/stunlist-com-grade-a-website.md
- name: preflight-x402-payment
  slug: stunlist-com-preflight-x402-payment
  url: https://artifacts.apis.io/stunlist-com/skills/stunlist-com-preflight-x402-payment.md
- name: stunlist-com-skill
  slug: stunlist-com-skill
  url: https://artifacts.apis.io/stunlist-com/skills/stunlist-com-skill.md
slug: stunlist-com
tags:
- Company
- Directory
- AI Agents
- Agent Readiness
- MCP
- A2A
- x402
- Payments
- Solana
- Website Grading
website: https://stunlist.com/
---
