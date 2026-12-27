---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 33.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: FairSeal Agentic Access
  operation_count: 16
  slug: fairseal-io-agentic-access
  summary_line: 16 operations · 6 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: 'Model Context Protocol server wrapping the FairSeal API: entropy, games, verification, RNG, local content hashing, agent decision notarization, Base anchoring, spot assignment and receipt verification'
  name: FairSeal MCP Server
  slug: fairseal-mcp
- baseURL: https://x402.fairseal.io
  baseurl_source: declared
  description: The Anchoring API from FairSeal, for anchoring.
  name: FairSeal Anchoring API
  slug: fairseal-io-anchoring-api
- baseURL: https://x402.fairseal.io
  baseurl_source: declared
  description: The Data Safety API from FairSeal, for data safety.
  name: FairSeal Data Safety API
  slug: fairseal-io-data-safety-api
- baseURL: https://x402.fairseal.io
  baseurl_source: declared
  description: The Discovery API from FairSeal, for discovery.
  name: FairSeal Discovery API
  slug: fairseal-io-discovery-api
- baseURL: https://api.fairseal.io
  baseurl_source: declared
  description: Raw entropy and RNG generation
  name: FairSeal Entropy API
  slug: fairseal-io-entropy-api
- baseURL: https://api.fairseal.io
  baseurl_source: declared
  description: Game catalog, betting, and results
  name: FairSeal Games API
  slug: fairseal-io-games-api
- baseURL: https://x402.fairseal.io
  baseurl_source: declared
  description: The Randomness API from FairSeal, for randomness.
  name: FairSeal Randomness API
  slug: fairseal-io-randomness-api
- baseURL: https://api.fairseal.io
  baseurl_source: declared
  description: Health, stats, and service info
  name: FairSeal System API
  slug: fairseal-io-system-api
- baseURL: https://x402.fairseal.io
  baseurl_source: declared
  description: Provably fair game verification
  name: FairSeal Verification API
  slug: fairseal-io-verification-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/fairseal-io/agentic-access/fairseal-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fairseal-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fairseal-io/plans/fairseal-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fairseal-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fairseal-io/rules/fairseal-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fairseal-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fairseal-io/json-ld/fairseal-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fairseal-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fairseal-io/vocabulary/fairseal-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fairseal-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fairseal-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fairseal-io/data-model/fairseal-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fairseal-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fairseal-io/changelog/fairseal-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fairseal-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/fairseal-io/conventions/fairseal-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fairseal-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/fairseal-io/lifecycle/fairseal-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fairseal-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fairseal-io/errors/fairseal-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/fairseal-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/fairseal-io/errors/fairseal-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fairseal-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fairseal-io/conformance/fairseal-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fairseal-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fairseal-io/llms/fairseal-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fairseal-io-llms.txt
- group: build
  href: https://artifacts.apis.io/fairseal-io/mcp/fairseal-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fairseal-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fairseal-io/mcp/fairseal-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fairseal-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fairseal-io/well-known/fairseal-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fairseal-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fairseal-io/hosts/fairseal-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fairseal-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fairseal-io/integrations/fairseal-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fairseal-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/fairseal-io/packages/fairseal-io-packages.yml
  title: ''
  type: SDKs
  url: packages/fairseal-io-packages.yml
- group: build
  href: https://artifacts.apis.io/fairseal-io/packages/fairseal-io-packages.yml
  title: ''
  type: Packages
  url: packages/fairseal-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/fairseal-io/authentication/fairseal-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fairseal-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fairseal-io/security/fairseal-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fairseal-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fairseal.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api.fairseal.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.fairseal.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://fairseal.io/docs/notarize
- group: operate
  title: ''
  type: ChangeLog
  url: https://fairseal.io/changelog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fairseal-io/fairseal
- group: operate
  title: ''
  type: IncidentNotification
  url: https://fairseal.io/transparency.html
created: '2026-12-24'
description: FairSeal is a verifiable execution evidence protocol that issues cryptographic receipts with external time anchoring for AI agent decisions and gaming fairness. Its key-authenticated API at api.fairseal.io serves provably fair games, verifiable VDF entropy and RNG, and public game verification, while a keyless x402 surface at x402.fairseal.io sells notarization, Merkle anchoring on Base, VEO verification, PII detection and verifiable randomness per call in USDC. An MCP server is published on npm and as a live endpoint, and receipts can be verified offline with the @fairseal/verify package.
json_schemas:
- name: BetAccepted
  property_count: 5
  slug: fairseal-io-bet-accepted
- name: PIIResponse
  property_count: 3
  slug: fairseal-io-piiresponse
- name: RNGResponse
  property_count: 5
  slug: fairseal-io-rngresponse
- name: ServiceManifest
  property_count: 6
  slug: fairseal-io-service-manifest
- name: VEOObject
  property_count: 7
  slug: fairseal-io-veoobject
- name: VEOVerifyResponse
  property_count: 4
  slug: fairseal-io-veoverify-response
jsonld:
- class_count: 6
  name: Fairseal Io Context
  property_count: 27
  slug: fairseal-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.fairseal.io requiring an API key; 18 tools listed.
  name: FairSeal MCP Server
  slug: fairseal-mcp-server
modified: '2026-12-24'
name: FairSeal
nav: Providers
network: true
overview: 'FairSeal publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Anchoring API, Data Safety API, Discovery API, and 6 more. Tagged areas include Company, Cryptography, Randomness, Provably Fair, and AI Agents.


  The FairSeal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FairSeal''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, and 25 more developer resources.'
plans:
- name: FairSeal Plans Pricing
  plan_count: 4
  slug: fairseal-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: FairSeal Rate Limits
  slug: fairseal-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: FairSeal API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: fairseal-io-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.7
  coverage:
    artifact_dirs: 26
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 72.2
    developer_ergonomics: 48.3
    discoverability: 71.7
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 87.5
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FairSeal Authentication
  slug: fairseal-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: FairSeal Domain Security
  slug: fairseal-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: fairseal-io-anchor-hash-on-base
  slug: fairseal-io-anchor-hash-on-base
  url: https://artifacts.apis.io/fairseal-io/skills/fairseal-io-anchor-hash-on-base.md
- name: fairseal-io-place-dice-bet-and-get-result
  slug: fairseal-io-place-dice-bet-and-get-result
  url: https://artifacts.apis.io/fairseal-io/skills/fairseal-io-place-dice-bet-and-get-result.md
- name: fairseal-io-verify-game-fairness
  slug: fairseal-io-verify-game-fairness
  url: https://artifacts.apis.io/fairseal-io/skills/fairseal-io-verify-game-fairness.md
slug: fairseal-io
tags:
- Company
- Cryptography
- Randomness
- Provably Fair
- AI Agents
- Notarization
- Blockchain
- x402
- Gaming
- Verification
website: https://fairseal.io/
---
