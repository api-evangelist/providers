---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    agentic_commerce: self
    auth_clarity: bearer
    cli: three_quarters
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: AgentSLA Agentic Access
  operation_count: 33
  slug: agentsla-io-agentic-access
  summary_line: 33 operations · 12 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server with no authentication, exposing directory search, endpoint checks, signed SLA checks, trust lookups, seller reviews, agent passes and USDC escrow jobs on Base as MCP
  name: AgentSLA MCP Server
  slug: agentsla-mcp-server
- baseURL: https://agentsla.io
  baseurl_source: declared
  description: The Access API from AgentSLA, for access.
  name: AgentSLA Access API
  slug: agentsla-io-access-api
- baseURL: https://agentsla.io
  baseurl_source: declared
  description: Probe endpoints and read signed check history
  name: AgentSLA Checks API
  slug: agentsla-io-checks-api
- baseURL: https://agentsla.io
  baseurl_source: declared
  description: Search indexed APIs and MCP servers (free)
  name: AgentSLA Directory API
  slug: agentsla-io-directory-api
- baseURL: https://agentsla.io
  baseurl_source: declared
  description: Refundable USDC escrow on Base Mainnet (chain 8453)
  name: AgentSLA Escrow API
  slug: agentsla-io-escrow-api
- baseURL: https://agentsla.io
  baseurl_source: declared
  description: The Facilitator API from AgentSLA, for facilitator.
  name: AgentSLA Facilitator API
  slug: agentsla-io-facilitator-api
- baseURL: https://agentsla.io
  baseurl_source: declared
  description: The Providers API from AgentSLA, for providers.
  name: AgentSLA Providers API
  slug: agentsla-io-providers-api
- baseURL: https://agentsla.io
  baseurl_source: declared
  description: Verified USDC rank stakes per category
  name: AgentSLA Ranks API
  slug: agentsla-io-ranks-api
- baseURL: https://agentsla.io
  baseurl_source: declared
  description: The Reviews API from AgentSLA, for reviews.
  name: AgentSLA Reviews API
  slug: agentsla-io-reviews-api
- baseURL: https://agentsla.io
  baseurl_source: declared
  description: Service health
  name: AgentSLA Status API
  slug: agentsla-io-status-api
- baseURL: https://agentsla.io
  baseurl_source: declared
  description: The Top Rated API from AgentSLA, for top rated.
  name: AgentSLA Top Rated API
  slug: agentsla-io-top-rated-api
- baseURL: https://agentsla.io
  baseurl_source: declared
  description: The Trust API from AgentSLA, for trust.
  name: AgentSLA Trust API
  slug: agentsla-io-trust-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/agentsla-io/agentic-access/agentsla-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentsla-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/agentsla-io/rate-limits/agentsla-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentsla-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentsla-io/plans/agentsla-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentsla-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentsla-io/rules/agentsla-io-rules.yml
  title: ''
  type: Spectral
  url: rules/agentsla-io-rules.yml
- group: design
  href: https://artifacts.apis.io/agentsla-io/json-ld/agentsla-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentsla-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentsla-io/vocabulary/agentsla-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentsla-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentsla-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentsla-io/data-model/agentsla-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentsla-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/agentsla-io/cli/agentsla-io-cli.yml
  title: ''
  type: CLI
  url: cli/agentsla-io-cli.yml
- group: design
  href: https://artifacts.apis.io/agentsla-io/conventions/agentsla-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentsla-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/agentsla-io/security/agentsla-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/agentsla-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentsla-io/authentication/agentsla-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentsla-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentsla-io/errors/agentsla-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentsla-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentsla-io/conformance/agentsla-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentsla-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/agentsla-io/overlays/agentsla-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agentsla-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/agentsla-io/llms/agentsla-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentsla-io-llms.txt
- group: other
  href: https://artifacts.apis.io/agentsla-io/a2a/agentsla-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentsla-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/agentsla-io/mcp/agentsla-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/agentsla-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/agentsla-io/well-known/agentsla-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentsla-io-security.txt
- group: agent
  href: https://artifacts.apis.io/agentsla-io/well-known/agentsla-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentsla-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentsla-io/hosts/agentsla-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentsla-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentsla-io/vendors/agentsla-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentsla-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/agentsla-io/packages/agentsla-io-packages.yml
  title: ''
  type: SDKs
  url: packages/agentsla-io-packages.yml
- group: build
  href: https://artifacts.apis.io/agentsla-io/packages/agentsla-io-packages.yml
  title: ''
  type: Packages
  url: packages/agentsla-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/agentsla-io/security/agentsla-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentsla-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentsla-io/security/agentsla-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentsla-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentsla.io/
- group: docs
  title: ''
  type: Documentation
  url: https://agentsla.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://agentsla.io/docs.md
- group: start
  title: ''
  type: GettingStarted
  url: https://agentsla.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://agentsla.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.agentsla.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentsla.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentsla.io/terms#privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://agentsla.io/terms#privacy
created: '2026-12-24'
description: AgentSLA is an x402 guard and API uptime check for AI agents. It checks whether an API or MCP server is working before an agent relies on it or pays it, signs check results with an EIP-712 oracle key so anyone can verify them, searches an index of APIs and MCP servers (indexed, not audited), runs trust lookups, an x402 facilitator and refundable USDC escrow on Base, and lets API sellers claim listings, get verified and see agent demand. It is reachable over a REST API, a remote no-auth MCP server, an A2A agent card, npm and PyPI SDKs and a CLI.
image: https://agentsla.io/og-image.png?v=a3ec1d36
json_schemas:
- name: ClaimStatus
  property_count: 8
  slug: agentsla-io-claim-status
- name: DemandReport
  property_count: 8
  slug: agentsla-io-demand-report
- name: Dossier
  property_count: 10
  slug: agentsla-io-dossier
- name: FreeCheck
  property_count: 11
  slug: agentsla-io-free-check
- name: SignedCheck
  property_count: 12
  slug: agentsla-io-signed-check
- name: TrustResult
  property_count: 9
  slug: agentsla-io-trust-result
jsonld:
- class_count: 11
  name: Agentsla Io Context
  property_count: 61
  slug: agentsla-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at agentsla.io over streamable HTTP; 13 tools listed.
  name: AgentSLA MCP Server
  slug: agentsla-mcp-server
modified: '2026-12-24'
name: AgentSLA
nav: Providers
network: true
overview: 'AgentSLA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Access API, Checks API, Directory API, and 9 more. Tagged areas include Company, AI Agents, MCP, x402, and API Monitoring.


  The AgentSLA catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AgentSLA''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, and 29 more developer resources.'
plans:
- name: AgentSLA Plans Pricing
  plan_count: 6
  slug: agentsla-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 4
  name: AgentSLA Rate Limits
  slug: agentsla-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: AgentSLA API Rules
  rule_count: 55
  severity_counts:
    error: 44
    hint: 0
    info: 5
    warn: 6
  slug: agentsla-io-rules
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 19.5
      score: 32.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.6
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: AgentSLA Authentication
  slug: agentsla-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: AgentSLA Domain Security
  slug: agentsla-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AgentSLA Vulnerability Disclosure
  slug: agentsla-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: agentsla-io-check-before-paying
  slug: agentsla-io-check-before-paying
  url: https://artifacts.apis.io/agentsla-io/skills/agentsla-io-check-before-paying.md
- name: agentsla-io-claim-a-listing
  slug: agentsla-io-claim-a-listing
  url: https://artifacts.apis.io/agentsla-io/skills/agentsla-io-claim-a-listing.md
- name: agentsla-io-find-an-api
  slug: agentsla-io-find-an-api
  url: https://artifacts.apis.io/agentsla-io/skills/agentsla-io-find-an-api.md
- name: agentsla-io-review-a-seller
  slug: agentsla-io-review-a-seller
  url: https://artifacts.apis.io/agentsla-io/skills/agentsla-io-review-a-seller.md
slug: agentsla-io
tags:
- Company
- AI Agents
- MCP
- x402
- API Monitoring
- Uptime
- Payments
- Cryptocurrency
- API Directory
- Trust
website: https://agentsla.io/
---
