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
  band_gated_from: agent-native
  dimensions:
    agent_card: near-conformant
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
    event_surface_described: false
    idempotency: documented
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
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: CurlShip Agentic Access
  operation_count: 16
  slug: curlship-com-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 1
apis:
- baseURL: https://curlship.com
  baseurl_source: declared
  description: Dofollow badge verification.
  name: CurlShip Badge API
  slug: curlship-com-badge-api
- baseURL: https://curlship.com
  baseurl_source: declared
  conformant_ops: 1
  description: Paid-tier upgrades.
  name: CurlShip Billing API
  slug: curlship-com-billing-api
- baseURL: https://curlship.com
  baseurl_source: declared
  description: Self-service listing changes, with proof of ownership.
  name: CurlShip Edits API
  slug: curlship-com-edits-api
- baseURL: https://curlship.com
  baseurl_source: declared
  conformant_ops: 2
  description: Create and read directory listings.
  name: CurlShip Listings API
  slug: curlship-com-listings-api
- baseURL: https://curlship.com
  baseurl_source: declared
  conformant_ops: 3
  description: Live site counters.
  name: CurlShip Stats API
  slug: curlship-com-stats-api
- baseURL: https://curlship.com
  baseurl_source: declared
  description: USDC payments over the x402 protocol — a self-hosted facilitator settles on-chain; no checkout session, no keys to sign up for.
  name: CurlShip X402 API
  slug: curlship-com-x402-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/curlship-com/agentic-access/curlship-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/curlship-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/curlship-com/rate-limits/curlship-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/curlship-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/curlship-com/plans/curlship-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/curlship-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/curlship-com/rules/curlship-com-rules.yml
  title: ''
  type: Spectral
  url: rules/curlship-com-rules.yml
- group: design
  href: https://artifacts.apis.io/curlship-com/json-ld/curlship-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/curlship-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/curlship-com/vocabulary/curlship-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/curlship-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/curlship-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/curlship-com/data-model/curlship-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/curlship-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/curlship-com/changelog/curlship-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/curlship-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/curlship-com/conventions/curlship-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/curlship-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/curlship-com/conventions/curlship-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/curlship-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/curlship-com/security/curlship-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/curlship-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/curlship-com/authentication/curlship-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/curlship-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/curlship-com/lifecycle/curlship-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/curlship-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/curlship-com/errors/curlship-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/curlship-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/curlship-com/conformance/curlship-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/curlship-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/curlship-com/overlays/curlship-com-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/curlship-com-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/curlship-com/llms/curlship-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/curlship-com-llms.txt
- group: other
  href: https://artifacts.apis.io/curlship-com/a2a/curlship-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/curlship-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/curlship-com/mcp/curlship-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/curlship-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/curlship-com/mcp/curlship-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/curlship-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/curlship-com/well-known/curlship-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/curlship-com-security.txt
- group: agent
  href: https://artifacts.apis.io/curlship-com/well-known/curlship-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/curlship-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/curlship-com/hosts/curlship-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/curlship-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/curlship-com/vendors/curlship-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/curlship-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://curlship.com/
- group: docs
  title: ''
  type: APIReference
  url: https://curlship.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://curlship.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://curlship.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://curlship.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://curlship.com/support
- group: company
  title: ''
  type: About
  url: https://curlship.com/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://curlship.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://curlship.com/privacy
- group: auth
  href: https://artifacts.apis.io/curlship-com/security/curlship-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/curlship-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/curlship-com/security/curlship-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curlship-com-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/curlship-com/terms/curlship-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/curlship-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/curlship-com/privacy/curlship-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/curlship-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/curlship-com/eligibility/curlship-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/curlship-com-eligibility.yml
created: '2026-11-04'
description: 'CurlShip (curlship.com) is a bot-friendly product directory built by indie developer Marcin Dudek that treats automated submissions as a feature: developers and AI agents can list a product with a single curl command against its REST API, through its MCP server, or via x402 USDC payment, with no account and no approval queue. Listings index OG tags automatically and are grouped by tier, from a free tier through paid plans starting at $1/month up to Platinum at $49/year and a bid-based Featured slot; the site publishes an OpenAPI reference, llms.txt, agents.md and agents.json for machine consumers.'
image: https://curlship.com/og-image.png
json_schemas:
- name: Listing
  property_count: 10
  slug: curlship-com-listing
jsonld:
- class_count: 2
  name: Curlship Com Context
  property_count: 12
  slug: curlship-com-context
layout: provider
mcp_servers:
- description: 'Official remote MCP server advertised by CurlShip in llms.txt ("MCP: https://curlship.com/mcp") and agents.md. Probed 2026-11-04 with JSON-RPC initialize (HTTP 200, serverInfo CurlShip v1, protocolVer'
  name: CurlShip MCP Server
  slug: curlship-mcp-server
modified: '2026-11-04'
name: CurlShip
nav: Providers
network: true
overview: 'CurlShip publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Badge API, Billing API, Edits API, and 3 more. Tagged areas include Company, Directory, Product Listings, Developer Tools, and MCP.


  The CurlShip catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CurlShip''s developer surface includes changelog, authentication, API reference, documentation, pricing, support, and 33 more developer resources.'
plans:
- name: CurlShip Plans Pricing
  plan_count: 7
  slug: curlship-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: CurlShip Rate Limits
  slug: curlship-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: CurlShip API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: curlship-com-rules
score:
  band: strong
  composite: 57.2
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
    base: 55.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.15
  coverage:
    artifact_dirs: 32
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 65.5
    developer_ergonomics: 34.3
    discoverability: 85.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
    score: 0.0
security:
- kind: authentication
  name: CurlShip Authentication
  slug: curlship-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CurlShip Domain Security
  slug: curlship-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CurlShip Vulnerability Disclosure
  slug: curlship-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: curlship-browse-directory
  slug: curlship-com-browse-directory
  url: https://artifacts.apis.io/curlship-com/skills/curlship-com-browse-directory.md
- name: curlship-edit-listing
  slug: curlship-com-edit-listing
  url: https://artifacts.apis.io/curlship-com/skills/curlship-com-edit-listing.md
- name: curlship-featured-bid
  slug: curlship-com-featured-bid
  url: https://artifacts.apis.io/curlship-com/skills/curlship-com-featured-bid.md
- name: curlship-submit-listing
  slug: curlship-com-submit-listing
  url: https://artifacts.apis.io/curlship-com/skills/curlship-com-submit-listing.md
slug: curlship-com
tags:
- Company
- Directory
- Product Listings
- Developer Tools
- MCP
- AI Agents
- REST API
- Launch Platform
website: https://curlship.com/
---
