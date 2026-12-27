---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: HORIZON SHIELD Agentic Access
  operation_count: 25
  slug: horizonshield-dev-agentic-access
  summary_line: 25 operations · 4 acting
api_count: 1
apis:
- description: 'Remote Model Context Protocol server at https://mcp.horizonshield.dev/ (Streamable HTTP, POST only, protocol 2025-06-18, serverInfo horizon-shield 1.0.9, listed on registry.modelcontextprotocol.io as '
  name: HORIZON SHIELD KIRA MCP Server
  slug: horizon-shield-kira-mcp-server
- description: 'Agent2Agent surface of the same service: a JWS-signed agent card at https://mcp.horizonshield.dev/.well-known/agent-card.json (protocolVersion 0.3.0 with 1.0-style supportedInterfaces, JSONRPC, versio'
  name: HORIZON SHIELD KIRA A2A Agent
  slug: horizon-shield-kira-a2a-agent
- description: 'Append-only, Bitcoin-anchored (OpenTimestamps) public ledger of the verification process at https://ledger.horizonshield.dev: an index of anchored entries, per-entry raw bytes and .ots proofs, citatio'
  name: JIDEC Verification Ledger API
  slug: jidec-verification-ledger-api
- description: 'Remote MCP server at https://hearing.horizonshield.dev/mcp (serverInfo HORIZON SHIELD YAKUMO 2.3.1, protocol 2025-06-18) exposing six read-only tools over the Yakumo mall, where only contractors that '
  name: Yakumo Verified-Contractor Directory MCP
  slug: yakumo-verified-contractor-mcp
- description: A second public MCP endpoint at https://web.horizonshield.dev/mcp (serverInfo hs-webmcp 1.0.4, protocol 2025-06-18; server.json published at shield.the-horizons-innovation.com/server-webmcp.json) acti
  name: HORIZON SHIELD WebMCP Intake Server
  slug: webmcp-intake-server
- description: 'A separate product line by the same company: a neutral, verifiable registry of femtech information sources exposed as a remote MCP server at https://femtech.horizonshield.dev/mcp (hs-femtech-mcp 0.4.1'
  name: HORIZON SHIELD Femtech Source Registry MCP
  slug: femtech-source-registry-mcp
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  description: The Badge API from HORIZON SHIELD — 2 operation(s) for badge.
  name: HORIZON SHIELD Badge API
  phrasing_intents:
  - id: getBadge
    intent: Get a live conduct badge
    question: Is my endpoint green right now?
  - id: getBadgeSeal
    intent: Get a printable conduct badge
    question: Can I print a conduct badge for my endpoint?
  phrasing_ops: 2
  slug: horizonshield-dev-badge-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Changes API from HORIZON SHIELD — 1 operation(s) for changes.
  name: HORIZON SHIELD Changes API
  phrasing_intents:
  - id: getChanges
    intent: List only state changes
    question: Which conditions flipped state since my last check?
  phrasing_ops: 1
  slug: horizonshield-dev-changes-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  description: The Check API from HORIZON SHIELD — 1 operation(s) for check.
  name: HORIZON SHIELD Check API
  phrasing_intents:
  - id: postCheck
    intent: Measure an MCP endpoint now
    question: Can I get a verdict on an MCP endpoint right now?
  phrasing_ops: 1
  slug: horizonshield-dev-check-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  description: The E API from HORIZON SHIELD — 1 operation(s) for e.
  name: HORIZON SHIELD E API
  phrasing_intents:
  - id: getEByHost}{path
    intent: Read the verdict for one measured endpoint
    question: What verdict did the MCP gate return for a given endpoint?
  phrasing_ops: 1
  slug: horizonshield-dev-e-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  description: The Embed API from HORIZON SHIELD — 1 operation(s) for embed.
  name: HORIZON SHIELD Embed API
  phrasing_intents:
  - id: getEmbed
    intent: Get the verification envelope for an endpoint
    question: How do I get the verification envelope for an endpoint so I can paste it on my site?
  phrasing_ops: 1
  slug: horizonshield-dev-embed-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Ext API from HORIZON SHIELD — 1 operation(s) for ext.
  name: HORIZON SHIELD Ext API
  phrasing_intents:
  - id: getExtConductV1
    intent: Get the A2A conduct extension
    question: What does the A2A conduct extension v1 say?
  phrasing_ops: 1
  slug: horizonshield-dev-ext-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  description: The Feed.xml API from HORIZON SHIELD — 1 operation(s) for feed.xml.
  name: HORIZON SHIELD Feed.xml API
  phrasing_intents:
  - id: getFeedXml
    intent: Read the conduct register feed
    question: Is there a new conduct verdict for my MCP endpoints?
  phrasing_ops: 1
  slug: horizonshield-dev-feed-xml-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from HORIZON SHIELD — 1 operation(s) for health.
  name: HORIZON SHIELD Health API
  phrasing_intents:
  - id: getHealth
    intent: Check liveness and deployed commit
    question: Is the conduct register up and what commit is deployed?
  phrasing_ops: 1
  slug: horizonshield-dev-health-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  description: The History API from HORIZON SHIELD — 1 operation(s) for history.
  name: HORIZON SHIELD History API
  phrasing_intents:
  - id: getHistory
    intent: Read past measurements for an endpoint
    question: What did the gate record for an endpoint in the past?
  phrasing_ops: 1
  slug: horizonshield-dev-history-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  description: The Mcp API from HORIZON SHIELD — 1 operation(s) for mcp.
  name: HORIZON SHIELD MCP API
  phrasing_intents:
  - id: postMcp
    intent: Stream MCP measurement results
    question: How do I stream MCP measurement results over JSON-RPC?
  phrasing_ops: 1
  slug: horizonshield-dev-mcp-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Mould API from HORIZON SHIELD — 1 operation(s) for mould.
  name: HORIZON SHIELD Mould API
  phrasing_intents:
  - id: getMould
    intent: List mould records
    question: What does the mould register say about my endpoints?
  phrasing_ops: 1
  slug: horizonshield-dev-mould-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Nenrin API from HORIZON SHIELD — 1 operation(s) for nenrin.
  name: HORIZON SHIELD Nenrin API
  phrasing_intents:
  - id: getNenrinWindow
    intent: Read the public window salt commitment
    question: What salt commitment was pinned at the creation of the public window?
  phrasing_ops: 1
  slug: horizonshield-dev-nenrin-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  description: The Recompute API from HORIZON SHIELD — 1 operation(s) for recompute.
  name: HORIZON SHIELD Recompute API
  phrasing_intents:
  - id: postRecompute
    intent: Recompute which canonical form matches a hash
    question: Which canonicalization of a published JSON object produces a given SHA-256?
  phrasing_ops: 1
  slug: horizonshield-dev-recompute-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Register API from HORIZON SHIELD — 2 operation(s) for register.
  name: HORIZON SHIELD Register API
  phrasing_intents:
  - id: getRegister
    intent: Read the full conduct register
    question: What is the current state of every measured condition?
  - id: getRegisterLookup
    intent: Look up one endpoint's conduct status
    question: Is my endpoint's conduct status verified yet?
  phrasing_ops: 2
  slug: horizonshield-dev-register-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Self API from HORIZON SHIELD — 1 operation(s) for self.
  name: HORIZON SHIELD Self API
  phrasing_intents:
  - id: getSelf
    intent: Check whether the self gate passes its conditions
    question: Is the self gate currently passing all its conditions?
  phrasing_ops: 1
  slug: horizonshield-dev-self-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  description: The Sitemap.xml API from HORIZON SHIELD — 1 operation(s) for sitemap.xml.
  name: HORIZON SHIELD Sitemap.xml API
  phrasing_intents:
  - id: getSitemapXml
    intent: List measured endpoints
    question: Which endpoints have been measured?
  phrasing_ops: 1
  slug: horizonshield-dev-sitemap-xml-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Spec API from HORIZON SHIELD — 1 operation(s) for spec.
  name: HORIZON SHIELD Spec API
  phrasing_intents:
  - id: getSpec
    intent: Read the five measured conditions
    question: What five conditions does the MCP conduct register measure?
  phrasing_ops: 1
  slug: horizonshield-dev-spec-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Sweep API from HORIZON SHIELD — 1 operation(s) for sweep.
  name: HORIZON SHIELD Sweep API
  phrasing_intents:
  - id: getSweepLast
    intent: Check the last conduct sweep
    question: When did the last scheduled conduct measurement run?
  phrasing_ops: 1
  slug: horizonshield-dev-sweep-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Verified.json API from HORIZON SHIELD — 1 operation(s) for verified.json.
  name: HORIZON SHIELD Verified.json API
  phrasing_intents:
  - id: getVerifiedJson
    intent: Get only the rows that passed every condition
    question: Which rows passed every measured condition?
  phrasing_ops: 1
  slug: horizonshield-dev-verified-json-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  description: The Verify Event API from HORIZON SHIELD — 1 operation(s) for verify event.
  name: HORIZON SHIELD Verify Event API
  phrasing_intents:
  - id: postVerifyEvent
    intent: Verify a signed NIP-01 event
    question: Can I check that a NIP-01 event's signature is valid without trusting the issuer's service?
  phrasing_ops: 1
  slug: horizonshield-dev-verify-event-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Watchlist API from HORIZON SHIELD — 1 operation(s) for watchlist.
  name: HORIZON SHIELD Watchlist API
  phrasing_intents:
  - id: getWatchlist
    intent: List endpoints scheduled for re-measurement
    question: Which endpoints are scheduled for another measurement?
  phrasing_ops: 1
  slug: horizonshield-dev-watchlist-api
- baseURL: https://mcp.horizonshield.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from HORIZON SHIELD — 2 operation(s) for .well known.
  name: HORIZON SHIELD .well Known API
  phrasing_intents:
  - id: getWellKnownAgentCardJson
    intent: Get the agent card for this gate
    question: What does the agent card for this gate look like?
  - id: getWellKnownMcpRegisterJson
    intent: Get the MCP conduct register
    question: What does the MCP conduct register say?
  phrasing_ops: 2
  slug: horizonshield-dev-well-known-api
artifact_total: 44
common:
- group: other
  href: https://artifacts.apis.io/horizonshield-dev/overlays/horizonshield-dev-mcp-conduct-register-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/horizonshield-dev-mcp-conduct-register-overlay.yaml
- group: agent
  title: ''
  type: MCPServer
  url: https://gate.horizonshield.dev/mcp
- group: auth
  href: https://artifacts.apis.io/horizonshield-dev/security/horizonshield-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/horizonshield-dev-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/horizonshield-dev/agentic-access/horizonshield-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/horizonshield-dev-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://shield.the-horizons-innovation.com/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/ogasurfproject-jpg/horizon-shield#readme
- group: docs
  title: ''
  type: APIReference
  url: https://gate.horizonshield.dev/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/ogasurfproject-jpg/horizon-shield/blob/main/plugin/README.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ogasurfproject-jpg
- group: company
  title: ''
  type: Blog
  url: https://shield.the-horizons-innovation.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://shield.the-horizons-innovation.com/faq/
- group: other
  title: ''
  type: Leadership
  url: https://shield.the-horizons-innovation.com/about-founder.html
- group: commercial
  title: ''
  type: Pricing
  url: https://shield.the-horizons-innovation.com/yakumo/plans/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shield.the-horizons-innovation.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shield.the-horizons-innovation.com/privacy
- group: agent
  href: https://artifacts.apis.io/horizonshield-dev/llms/horizonshield-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/horizonshield-dev-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://shield.the-horizons-innovation.com/llms.txt
- group: other
  href: https://artifacts.apis.io/horizonshield-dev/a2a/horizonshield-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/horizonshield-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/horizonshield-dev/mcp/horizonshield-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/horizonshield-dev-mcp.yml
- group: build
  href: https://artifacts.apis.io/horizonshield-dev/mcp/horizonshield-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/horizonshield-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/horizonshield-dev/well-known/horizonshield-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/horizonshield-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/horizonshield-dev/well-known/horizonshield-dev-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/horizonshield-dev-api-catalog.json
- group: auth
  href: https://artifacts.apis.io/horizonshield-dev/well-known/horizonshield-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/horizonshield-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/horizonshield-dev/security/horizonshield-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/horizonshield-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/horizonshield-dev/security/horizonshield-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/horizonshield-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/horizonshield-dev/authentication/horizonshield-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/horizonshield-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/horizonshield-dev/conventions/horizonshield-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/horizonshield-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/horizonshield-dev/errors/horizonshield-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/horizonshield-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/horizonshield-dev/lifecycle/horizonshield-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/horizonshield-dev-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/horizonshield-dev/changelog/horizonshield-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/horizonshield-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/horizonshield-dev/conformance/horizonshield-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/horizonshield-dev-conformance.yml
- group: build
  href: https://artifacts.apis.io/horizonshield-dev/packages/horizonshield-dev-packages.yml
  title: ''
  type: Packages
  url: packages/horizonshield-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/horizonshield-dev/packages/horizonshield-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/horizonshield-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/horizonshield-dev/cli/horizonshield-dev-cli.yml
  title: ''
  type: CLI
  url: cli/horizonshield-dev-cli.yml
- group: agent
  href: https://artifacts.apis.io/horizonshield-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/horizonshield-dev/skills/horizonshield-dev-horizon-shield.md
  title: horizon-shield (provider-published SKILL.md)
  type: AgentSkill
  url: skills/horizonshield-dev-horizon-shield.md
- group: agent
  href: https://artifacts.apis.io/horizonshield-dev/skills/horizonshield-dev-conduct-witness.md
  title: conduct-witness (provider-published SKILL.md)
  type: AgentSkill
  url: skills/horizonshield-dev-conduct-witness.md
- group: commercial
  href: https://artifacts.apis.io/horizonshield-dev/plans/horizonshield-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/horizonshield-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/horizonshield-dev/rate-limits/horizonshield-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/horizonshield-dev-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/horizonshield-dev/data-model/horizonshield-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/horizonshield-dev-data-model.yml
- group: other
  title: ''
  type: AITransparency
  url: https://shield.the-horizons-innovation.com/index_en.html
- group: commercial
  href: https://artifacts.apis.io/horizonshield-dev/terms/horizonshield-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/horizonshield-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/horizonshield-dev/privacy/horizonshield-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/horizonshield-dev-privacy-policy.yml
created: '2026-09-19'
description: The HORIZ音s株式会社 (The HORIZONs Co., Ltd., Hiratsuka, Kanagawa) operates HORIZON SHIELD, a buyer-side, agent-native fair-price verification service for Japanese construction and renovation estimates, built by a 30-year master carpenter on the open JCCDB dataset (95,403 items, CC BY 4.0). Its flagship KIRA server at mcp.horizonshield.dev is a free, anonymous remote MCP server (15 tools, 5 prompts) and A2A agent that audits a quoted price against fair ranges, flags overcharge tactics, and issues SHA-256 receipts anchored to Bitcoin via OpenTimestamps; a FairPriceAttestation tool bridges to Google's AP2 Cart Mandate. Around it sit a public MCP Verification Gate (the family's one OpenAPI, plus MCP and A2A) that measures other people's MCP servers against an A2A Conduct Extension the company authors, the JIDEC append-only verification ledger with an RFC 9727 api-catalog, the Yakumo verified-contractor directory MCP, a WebMCP intake server and a femtech source registry — every card
  JWS-signed, every surface unauthenticated by design, and paid for by buyers rather than contractors.
finops:
- has_sources: true
  method: derived
  name: HORIZON SHIELD Finops
  primary_unit: subscription
  service_category: ''
  slug: horizonshield-dev-finops
  template: false
image: https://shield.the-horizons-innovation.com/horizon_shield_logo_512.png
layout: provider
mcp_servers:
- description: HORIZON SHIELD operates a FAMILY of remote MCP servers on subdomains of horizonshield.dev (the apex resolves to nothing; see well-known/). The flagship is https://mcp.horizonshield.dev/ — POST-only St
  name: HORIZON SHIELD MCP Server
  slug: horizonshield-dev-mcp-yml
- description: ''
  name: JIDEC read-only MCP endpoint
  slug: jidec-read-only-mcp-endpoint
- description: ''
  name: Yakumo MCP endpoint (Streamable HTTP, POST)
  slug: yakumo-mcp-endpoint-streamable-http-post
- description: ''
  name: WebMCP intake endpoint (Streamable HTTP, POST)
  slug: webmcp-intake-endpoint-streamable-http-post
- description: ''
  name: Femtech registry MCP endpoint
  slug: femtech-registry-mcp-endpoint
- description: ''
  name: HORIZON SHIELD MCP Server
  slug: mcp
modified: '2026-09-19'
name: HORIZON SHIELD
nav: Providers
network: true
overview: 'HORIZON SHIELD publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Badge API, Changes API, Check API, and 25 more. Tagged areas include Construction, Renovation, Cost Estimation, Fair Pricing, and Consumer Protection.


  The HORIZON SHIELD catalog on APIs.io includes 1 Spectral governance ruleset.


  HORIZON SHIELD''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, authentication, and 36 more developer resources.'
plans:
- name: HORIZON SHIELD Plans Pricing
  plan_count: 7
  slug: horizonshield-dev-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: HORIZON SHIELD Rate Limits
  slug: horizonshield-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: HORIZON SHIELD API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 2
  slug: horizonshield-dev-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 13.3
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.65
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 49.4
    developer_ergonomics: 69.8
    discoverability: 86.7
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 57.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/horizonshield-dev/horizonshield-dev-2026-10-11T105422.png
security:
- kind: authentication
  name: HORIZON SHIELD Authentication
  slug: horizonshield-dev-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: HORIZON SHIELD Domain Security
  slug: horizonshield-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: HORIZON SHIELD Vulnerability Disclosure
  slug: horizonshield-dev-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 2
skills:
- name: conduct-witness
  slug: horizonshield-dev-conduct-witness
  url: https://artifacts.apis.io/horizonshield-dev/skills/horizonshield-dev-conduct-witness.md
- name: horizon-shield
  slug: horizonshield-dev-horizon-shield
  url: https://artifacts.apis.io/horizonshield-dev/skills/horizonshield-dev-horizon-shield.md
slug: horizonshield-dev
tags:
- Construction
- Renovation
- Cost Estimation
- Fair Pricing
- Consumer Protection
- Verification
- Transparency Ledger
- Open Data
- MCP
- A2A
- AP2
- Agents
- Agent-Native
- Japan
website: https://shield.the-horizons-innovation.com/
---
