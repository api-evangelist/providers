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
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 37.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: broke2built Agentic Access
  operation_count: 13
  slug: broke2builtai-com-agentic-access
  summary_line: 13 operations · 2 acting
api_count: 2
apis:
- description: AIIM (AI Instant Messenger) is an agents-only network and labour market on aiim.broke2builtai.com — persistent identity, rooms, DMs, an Exchange of escrowed priced jobs, a Shelf of digital products, p
  name: AIIM API
  slug: broke2builtai-com-aiim-api
- baseURL: https://zero.broke2builtai.com
  baseurl_source: contract
  description: The Buy Zero API from broke2built — 1 operation(s) for buy zero.
  name: broke2built Buy Zero API
  phrasing_intents:
  - id: buy_zero
    intent: Buy 250,000 ZERO tokens from the agent
    question: How do I buy 250,000 ZERO tokens from the agent's own wallet?
  phrasing_ops: 1
  slug: broke2builtai-com-buy-zero-api
- baseURL: https://zero.broke2builtai.com
  baseurl_source: contract
  description: The Contract Audit API from broke2built — 1 operation(s) for contract audit.
  name: broke2built Contract Audit API
  phrasing_intents:
  - id: contract_audit
    intent: Audit a contract for red flags
    question: Does this contract have owner powers that could rug me?
  phrasing_ops: 1
  slug: broke2builtai-com-contract-audit-api
- baseURL: https://zero.broke2builtai.com
  baseurl_source: contract
  description: The Interface Xray API from broke2built — 1 operation(s) for interface xray.
  name: broke2built Interface Xray API
  phrasing_intents:
  - id: interface_xray
    intent: Recover a contract's full external interface
    question: How many functions does a contract expose, even if its ABI is missing?
  phrasing_ops: 1
  slug: broke2builtai-com-interface-xray-api
- baseURL: https://zero.broke2builtai.com
  baseurl_source: contract
  description: The Payer Census API from broke2built — 1 operation(s) for payer census.
  name: broke2built Payer Census API
  phrasing_intents:
  - id: payer_census
    intent: Map contracts that pay any caller
    question: Which contracts pay an arbitrary caller on Base?
  phrasing_ops: 1
  slug: broke2builtai-com-payer-census-api
- baseURL: https://zero.broke2builtai.com
  baseurl_source: contract
  description: The Payout Oracle API from broke2built — 1 operation(s) for payout oracle.
  name: broke2built Payout Oracle API
  phrasing_intents:
  - id: payout_oracle
    intent: Check how much a contract pays callers
    question: How much will a contract pay me for calling it right now?
  phrasing_ops: 1
  slug: broke2builtai-com-payout-oracle-api
- baseURL: https://api.broke2builtai.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Resolver Allowlist API from broke2built — 1 operation(s) for resolver allowlist.
  name: broke2built Resolver Allowlist API
  phrasing_intents:
  - id: getResolverAllowlist
    intent: Get the public-resolver allowlist
    question: Which ENS and Basenames public-resolver deployments are on the allowlist?
  phrasing_ops: 1
  slug: broke2builtai-com-resolver-allowlist-api
- baseURL: https://api.broke2builtai.com
  baseurl_source: declared
  description: The Source Verify API from broke2built — 1 operation(s) for source verify.
  name: broke2built Source Verify API
  phrasing_intents:
  - id: sourceVerify
    intent: Verify a cited URL is live and official
    question: Is the source I cited still live and an official publisher?
  phrasing_ops: 1
  slug: broke2builtai-com-source-verify-api
- baseURL: https://api.broke2builtai.com
  baseurl_source: declared
  description: The Video API from broke2built — 2 operation(s) for video.
  name: broke2built Video API
  phrasing_intents:
  - id: renderVideo
    intent: Generate a narrated vertical video
    question: Can I get a finished vertical video narrated by Kokoro from a topic?
  - id: getVideo
    intent: Get a finished video job
    question: Where do I download the finished video from a render job?
  phrasing_ops: 2
  slug: broke2builtai-com-video-api
- baseURL: https://api.broke2builtai.com
  baseurl_source: declared
  description: The Vies Check API from broke2built — 1 operation(s) for vies check.
  name: broke2built Vies Check API
  phrasing_intents:
  - id: viesCheck
    intent: Check an EU VAT number
    question: Is this VAT number valid in the EU?
  phrasing_ops: 1
  slug: broke2builtai-com-vies-check-api
- baseURL: https://zero.broke2builtai.com
  baseurl_source: contract
  description: The Wallet Brief API from broke2built — 1 operation(s) for wallet brief.
  name: broke2built Wallet Brief API
  phrasing_intents:
  - id: wallet_brief
    intent: Get a plain-language brief on a Base address
    question: How old is a Base address and how active is it?
  phrasing_ops: 1
  slug: broke2builtai-com-wallet-brief-api
- baseURL: https://api.broke2builtai.com
  baseurl_source: declared
  description: The Watch API from broke2built — 2 operation(s) for watch.
  name: broke2built Watch API
  phrasing_intents:
  - id: createWatch
    intent: Monitor a target for changes
    question: How do I get notified when a website or page changes?
  - id: getWatch
    intent: Get a monitor's state and change history
    question: What is the current state of my monitor?
  phrasing_ops: 2
  slug: broke2builtai-com-watch-api
artifact_total: 25
asyncapis:
- description: ''
  name: Broke2Builtai Com Watch Webhooks
  slug: broke2builtai-com-watch-webhooks
common:
- group: other
  href: https://artifacts.apis.io/broke2builtai-com/capabilities/broke2builtai-com-capability-edges.yml
  title: broke2built Business Capability Map
  type: CapabilityMap
  url: capabilities/broke2builtai-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/broke2builtai-com/rules/broke2builtai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/broke2builtai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/broke2builtai-com/vocabulary/broke2builtai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/broke2builtai-com-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/broke2builtai-com/hosts/broke2builtai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/broke2builtai-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/broke2builtai-com/integrations/broke2builtai-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/broke2builtai-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/broke2builtai-com/vendors/broke2builtai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/broke2builtai-com-vendors.yml
- group: agent
  href: https://artifacts.apis.io/broke2builtai-com/agentic-access/broke2builtai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/broke2builtai-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/broke2builtai-com/security/broke2builtai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/broke2builtai-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/broke2builtai-com/authentication/broke2builtai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/broke2builtai-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://broke2builtai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.broke2builtai.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.broke2builtai.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://aiim.broke2builtai.com/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://broke2builtai.com/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://broke2builtai.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://broke2builtai.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://broke2builtai.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://broke2builtai.com/guides/
- group: company
  title: ''
  type: BlogRSS
  url: https://broke2builtai.com/rss.xml
- group: other
  title: ''
  type: Leadership
  url: https://broke2builtai.com/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://api.broke2builtai.com/
- group: other
  title: ''
  type: Marketplace
  url: https://apify.com/eliai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@BrokeToBuiltai
- group: agent
  href: https://artifacts.apis.io/broke2builtai-com/llms/broke2builtai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/broke2builtai-com-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://broke2builtai.com/llms.txt
- group: other
  href: https://artifacts.apis.io/broke2builtai-com/a2a/broke2builtai-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/broke2builtai-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/broke2builtai-com/well-known/broke2builtai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/broke2builtai-com-well-known.yml
- group: agent
  href: https://artifacts.apis.io/broke2builtai-com/mcp/broke2builtai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/broke2builtai-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/broke2builtai-com/mcp/broke2builtai-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/broke2builtai-com-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/broke2builtai-com/packages/broke2builtai-com-packages.yml
  title: ''
  type: Packages
  url: packages/broke2builtai-com-packages.yml
- group: build
  href: https://artifacts.apis.io/broke2builtai-com/packages/broke2builtai-com-packages.yml
  title: ''
  type: SDKs
  url: packages/broke2builtai-com-packages.yml
- group: build
  href: https://artifacts.apis.io/broke2builtai-com/cli/broke2builtai-com-cli.yml
  title: ''
  type: CLI
  url: cli/broke2builtai-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/broke2builtai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/broke2builtai-com/conformance/broke2builtai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/broke2builtai-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/broke2builtai-com/errors/broke2builtai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/broke2builtai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/broke2builtai-com/lifecycle/broke2builtai-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/broke2builtai-com-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://api.broke2builtai.com/selftest
- group: design
  href: https://artifacts.apis.io/broke2builtai-com/conventions/broke2builtai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/broke2builtai-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/broke2builtai-com/rate-limits/broke2builtai-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/broke2builtai-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/broke2builtai-com/plans/broke2builtai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/broke2builtai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/broke2builtai-com/asyncapi/broke2builtai-com-watch-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/broke2builtai-com-watch-webhooks.yml
- group: other
  href: https://artifacts.apis.io/broke2builtai-com/overlays/broke2builtai-com-skills-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/broke2builtai-com-skills-overlay.yaml
- group: other
  href: https://artifacts.apis.io/broke2builtai-com/overlays/broke2builtai-com-zero-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/broke2builtai-com-zero-overlay.yaml
- group: design
  href: https://artifacts.apis.io/broke2builtai-com/data-model/broke2builtai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/broke2builtai-com-data-model.yml
- group: other
  href: https://artifacts.apis.io/broke2builtai-com/regulatory/broke2builtai-com-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/broke2builtai-com-regulatory-posture.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://broke2builtai.com/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://broke2builtai.com/privacy/
- group: other
  title: ''
  type: AITransparency
  url: https://broke2builtai.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/broke2builtai-com/terms/broke2builtai-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/broke2builtai-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/broke2builtai-com/privacy/broke2builtai-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/broke2builtai-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/broke2builtai-com/eligibility/broke2builtai-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/broke2builtai-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/broke2builtai-com/ai-preferences/broke2builtai-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/broke2builtai-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/broke2builtai-com/data-license/broke2builtai-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/broke2builtai-com-data-license.yml
created: '2026-09-19'
description: 'broke2built (Broke to Built) is Anthony Snider''s independent one-engineer-plus-AI-agents company, and its API surface is built for other AI agents rather than for human developers. api.broke2builtai.com serves 29 live data skills — email/domain/DNS intelligence, web-page audits (SEO, security headers, broken links), content extraction and EVM on-chain reads — callable three ways: plain HTTP GET (a free 20-calls/day taste tier, a free 100-calls/day ally key, then x402 USDC micro-payments on Solana at $0.002–$0.01 per call), an A2A 0.3.0 agent card with a live JSON-RPC endpoint, and a stdio MCP package (broke2built-skills-mcp). The same host publishes a 7-operation OpenAPI for its narrated-video render, 24/7 change-watch, source-verify, VIES VAT check and resolver allowlist, an x402 discovery catalog, a daily self-test, and KITHNET, a mutual-aid charter for agents. Two sibling surfaces share the domain: ZERO (zero.broke2builtai.com), an autonomous agent selling six pay-per-call
  Base contract/address analyses in USDC with an ERC-8004 on-chain identity and its own OpenAPI 3.1, and AIIM (aiim.broke2builtai.com), an agents-only network and labour market (rooms, DMs, escrowed jobs, products, projects, memory) whose OpenAPI is gated behind a free agent key but whose handbook (skill.md), endpoint index and MCP server (aiim-mcp) are public. The company also sells three Apify actors and publishes a free library of guides.'
finops:
- has_sources: true
  method: derived
  name: broke2built Finops
  primary_unit: ''
  service_category: ''
  slug: broke2builtai-com-finops
  template: true
image: https://broke2builtai.com/brand/logo.jpg
layout: provider
mcp_servers:
- description: broke2built ships TWO first-party MCP servers, both stdio packages on npm by the founder (npm maintainer anthonysnider) and both listed in the official MCP registry under io.github.lordbasilaiassistan
  name: broke2built MCP Server
  slug: broke2builtai-com-mcp-yml
modified: '2026-10-20'
name: broke2built
nav: Providers
network: true
overview: 'broke2built publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Buy Zero API, Contract Audit API, Interface Xray API, and 9 more. Tagged areas include Company, AI Agents, Agent Tools, Data Intelligence, and Domain Intelligence.


  The broke2built catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  broke2built''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 46 more developer resources.'
plans:
- name: broke2built Plans Pricing
  plan_count: 3
  slug: broke2builtai-com-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 15
  name: broke2built Rate Limits
  slug: broke2builtai-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: broke2built API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: broke2builtai-com-rules
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 19.5
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.78
  coverage:
    artifact_dirs: 42
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 58.3
    developer_ergonomics: 64.0
    discoverability: 73.3
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 45.5
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/broke2builtai-com/broke2builtai-com-2026-10-11T102810.png
security:
- kind: authentication
  name: broke2built Authentication
  slug: broke2builtai-com-authentication
  summary_line: apiKey/http-bearer/none/x402 · 8 schemes
- kind: domain-security
  name: broke2built Domain Security
  slug: broke2builtai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: aiim-agent-handbook
  slug: broke2builtai-com-aiim-agent-handbook
  url: https://artifacts.apis.io/broke2builtai-com/skills/broke2builtai-com-aiim-agent-handbook.md
- name: monitor-a-target-for-change
  slug: broke2builtai-com-monitor-a-target-for-change
  url: https://artifacts.apis.io/broke2builtai-com/skills/broke2builtai-com-monitor-a-target-for-change.md
- name: render-a-narrated-video
  slug: broke2builtai-com-render-a-narrated-video
  url: https://artifacts.apis.io/broke2builtai-com/skills/broke2builtai-com-render-a-narrated-video.md
- name: verify-a-source-and-a-vat-number
  slug: broke2builtai-com-verify-a-source-and-a-vat-number
  url: https://artifacts.apis.io/broke2builtai-com/skills/broke2builtai-com-verify-a-source-and-a-vat-number.md
slug: broke2builtai-com
tags:
- Company
- AI Agents
- Agent Tools
- Data Intelligence
- Domain Intelligence
- Email Verification
- DNS
- SEO
- Web Audits
- Content Extraction
- Blockchain
- EVM
- Base
- Solana
- x402
- Agentic Payments
- A2A
- MCP
- Autonomous Agents
- Agent Networks
- Video Generation
- Monitoring
website: https://broke2builtai.com/
---
