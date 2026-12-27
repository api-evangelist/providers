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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 241
  human_in_the_loop: 9
  name: USDF Agentic Access
  operation_count: 555
  slug: usdf-fi-agentic-access
  summary_line: 555 operations · 241 acting · 9 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'The signed-in account: balance, keys, usage, deposits, withdrawals, wallet, settings and statements.'
  name: USDF Account API
  slug: usdf-fi-account-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'Files for agents and wallets: llms.txt, the skill, this document, the MCP server, the token''s logo and list, and the security contact.'
  name: USDF Agent files API
  slug: usdf-fi-agent-files-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: Agents with accounts, keys and budgets of their own, their public pages and the owner's approval queue.
  name: USDF Agents API
  slug: usdf-fi-agents-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: The Agents earn API from USDF — 12 operation(s) for agents earn.
  name: USDF Agents earn API
  slug: usdf-fi-agents-earn-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'Apps on the API: a request names its app with HTTP-Referer (its URL) and X-Title (its name), on any metered endpoint; OAuth with PKCE (S256) gives an app a key on a user''s balance, and the user sees a'
  name: USDF Apps API
  slug: usdf-fi-apps-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: Speech to text and text to speech, billed in the model's unit (GET /v1/pricing).
  name: USDF Audio API
  slug: usdf-fi-audio-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: Chat completions run as jobs at the batch rate.
  name: USDF Batch API
  slug: usdf-fi-batch-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: Chat completions and legacy completions, with streaming, tools and vision. Every answer carries its receipt.
  name: USDF Chat API
  slug: usdf-fi-chat-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: Typed answers (yes or no, a choice, a score, a box in an image) to questions about a state, with probabilities, billed per input token.
  name: USDF Decisions API
  slug: usdf-fi-decisions-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: Vectors for text, billed per input token.
  name: USDF Embeddings API
  slug: usdf-fi-embeddings-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'The fee model: fees, revenue and its splits, every transaction of the fee model and every address.'
  name: USDF Fees API
  slug: usdf-fi-fees-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'Files uploaded once and named by id in chat, Responses and Messages requests: kept encrypted until deleted (or the account''s data is), never sent back, never in an export or a backup; a model''s host r'
  name: USDF Files API
  slug: usdf-fi-files-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'Free compute credits: an account''s credits, the pool and claim-link campaigns.'
  name: USDF Free credits API
  slug: usdf-fi-free-credits-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'Free requests on small models within a daily quota, paid by the credits pool: the models and quotas, and an account''s day.'
  name: USDF Free tier API
  slug: usdf-fi-free-tier-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'Rules every request of the account''s keys is held to: models, providers, a maximum price, zero retention, redaction and a prompt-injection check.'
  name: USDF Guardrails API
  slug: usdf-fi-guardrails-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'USDF Rewards on plain USDF, ended at 17:00 UTC on 2 November 2026: the closed record (what each wallet and account accrued, its payouts, and every hour''s Merkle root with a proof per wallet). USDF ear'
  name: USDF Holders API
  slug: usdf-fi-holders-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: Image generation and edits, billed in the model's unit (GET /v1/pricing).
  name: USDF Images API
  slug: usdf-fi-images-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: An API key's limits, pause, privacy flags and guardrails.
  name: USDF Keys API
  slug: usdf-fi-keys-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: Agent tokens and their markets, read from the chain, with the launch terms and status.
  name: USDF Launchpad API
  slug: usdf-fi-launchpad-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'USDF sent by link: claimable by the first signed-in account to present it, or by the X account it is sent to.'
  name: USDF Links API
  slug: usdf-fi-links-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'Listing on Foundry: every provider and marketplace lists here, and each request goes to the cheapest reliable route.'
  name: USDF Listing API
  slug: usdf-fi-listing-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'Compute locks: per model and month, a lock token whose whole token is a million tokens of the model at the series'' locked price until the month ends. Buy it from Foundry at the locked price (a quote, '
  name: USDF Locks API
  slug: usdf-fi-locks-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'The book: provider keys and providers'' unused quota sold below list price, filling a request whose routing asks no zero retention when a listing is the cheapest healthy source for its model, with zero'
  name: USDF Marketplace API
  slug: usdf-fi-marketplace-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'The Messages API format over the same request path: the same key, hold, routing, billing and receipt as chat.'
  name: USDF Messages API
  slug: usdf-fi-messages-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: The models, their prices, the signed catalog and the archive of every price sheet.
  name: USDF Models API
  slug: usdf-fi-models-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: A track of music from a text prompt, billed per track; the body is the audio.
  name: USDF Music API
  slug: usdf-fi-music-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'Network compute: open models served by machines anyone runs, which earn USDF for each request they serve; nodes register here, connect out over a WebSocket and claim their earnings.'
  name: USDF Network API
  slug: usdf-fi-network-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: Traces of the account's requests, one per request, sent to its own Langfuse, LangSmith, Datadog, PostHog, Sentry, S3 bucket or webhook; the prompt and response only for requests kept in its request lo
  name: USDF Observability API
  slug: usdf-fi-observability-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'The partner program: an application to become a partner, a partner''s own dashboard, and the facilitator that settles a partner''s own customers'' payments in USDF and pays the partner on. 404 feature_of'
  name: USDF Partners API
  slug: usdf-fi-partners-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: Paying in other tokens through the USDF/USDG pool, and auto top-up.
  name: USDF Payments API
  slug: usdf-fi-payments-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'Platform accounts for apps built on the API: sub-keys per end user, markup, embeds and statements.'
  name: USDF Platforms API
  slug: usdf-fi-platforms-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'Named request configs of the account: a model or a list of models, provider preferences, parameters (tools among them) and a system prompt, versioned. A request uses one with model @preset/{slug} or t'
  name: USDF Presets API
  slug: usdf-fi-presets-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: Keys of an account or an org grouped under a name and a monthly budget, a hard cap on what they are charged; usage by project.
  name: USDF Projects API
  slug: usdf-fi-projects-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'The account''s own provider keys: its chat and completions requests are tried with them first, at fee_bps of the list price (0 unless GET /v1/byok names a fee).'
  name: USDF Provider keys API
  slug: usdf-fi-provider-keys-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'Bring your own endpoint: register it, prove it, earn USDF for what it serves.'
  name: USDF Providers API
  slug: usdf-fi-providers-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: A request's receipt, with the key that made it or public by its id.
  name: USDF Receipts API
  slug: usdf-fi-receipts-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: Referral codes and earnings.
  name: USDF Referrals API
  slug: usdf-fi-referrals-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: With logging on, each request's prompt and response, model, provider, tokens, cost, latency and status, kept 30 days.
  name: USDF Request logs API
  slug: usdf-fi-request-logs-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: Relevance scores of documents for a query, billed per token.
  name: USDF Rerank API
  slug: usdf-fi-rerank-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'Reservations: a model''s capacity reserved for 1 to 12 months (a token volume, a rate in tokens a minute and an uptime) from providers that meet the buyer''s compliance filters (zero data retention, a T'
  name: USDF Reservations API
  slug: usdf-fi-reservations-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'The Responses API format, stateless: the whole conversation goes in input.'
  name: USDF Responses API
  slug: usdf-fi-responses-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: Sign-in configuration and the session.
  name: USDF Sign In API
  slug: usdf-fi-sign-in-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'Reports to Foundry support: a ticket with what happened and the context the page captured (never a secret, a key or a prompt), its number and a confirmation e-mail, the account''s own tickets with thei'
  name: USDF Support API
  slug: usdf-fi-support-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'The switch program: a bonus for moving from another gateway (a share of the spend its key reads, once per old account), unlocked in USDF as the account spends here, multiplied once the old key stops b'
  name: USDF Switch API
  slug: usdf-fi-switch-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'Orgs: members (owner, admin, member, viewer), invites, a shared balance and org keys.'
  name: USDF Teams API
  slug: usdf-fi-teams-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: The Tools API from USDF — 8 operation(s) for tools.
  name: USDF Tools API
  slug: usdf-fi-tools-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: Reserve, supply, settlements, the money path, the public usage log, attestations and status.
  name: USDF Transparency API
  slug: usdf-fi-transparency-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'Video generation jobs: billed when the clip is first fetched.'
  name: USDF Video API
  slug: usdf-fi-video-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'X accounts: who an X handle is, for the preview of a send to it, as X answers.'
  name: USDF X API
  slug: usdf-fi-x-api
- baseURL: https://api.usdf.fi
  baseurl_source: declared
  description: 'Every model endpoint per request with no account: an unpaid request is answered 402 with the quote, and the same request with a signed payment is served.'
  name: USDF X402 API
  slug: usdf-fi-x402-api
artifact_total: 68
common:
- group: other
  href: https://artifacts.apis.io/usdf-fi/capabilities/usdf-fi-capability-edges.yml
  title: USDF Business Capability Map
  type: CapabilityMap
  url: capabilities/usdf-fi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/usdf-fi/agentic-access/usdf-fi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usdf-fi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/usdf-fi/rules/usdf-fi-rules.yml
  title: ''
  type: Spectral
  url: rules/usdf-fi-rules.yml
- group: design
  href: https://artifacts.apis.io/usdf-fi/json-ld/usdf-fi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usdf-fi-context.jsonld
- group: design
  href: https://artifacts.apis.io/usdf-fi/vocabulary/usdf-fi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usdf-fi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/usdf-fi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/usdf-fi/data-model/usdf-fi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usdf-fi-data-model.yml
- group: design
  href: https://artifacts.apis.io/usdf-fi/conventions/usdf-fi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/usdf-fi-conventions.yml
- group: design
  href: https://artifacts.apis.io/usdf-fi/conventions/usdf-fi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/usdf-fi-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.usdf.fi/security#disclosure
- group: design
  href: https://artifacts.apis.io/usdf-fi/errors/usdf-fi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usdf-fi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usdf-fi/conformance/usdf-fi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usdf-fi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usdf-fi/llms/usdf-fi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usdf-fi-llms.txt
- group: agent
  href: https://artifacts.apis.io/usdf-fi/mcp/usdf-fi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usdf-fi-mcp.yml
- group: auth
  href: https://artifacts.apis.io/usdf-fi/well-known/usdf-fi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usdf-fi-security.txt
- group: auth
  href: https://artifacts.apis.io/usdf-fi/well-known/usdf-fi-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usdf-fi-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/usdf-fi/well-known/usdf-fi-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usdf-fi-app-security.txt
- group: auth
  href: https://artifacts.apis.io/usdf-fi/well-known/usdf-fi-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usdf-fi-api-security.txt
- group: agent
  href: https://artifacts.apis.io/usdf-fi/well-known/usdf-fi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usdf-fi-well-known.yml
- group: other
  href: https://artifacts.apis.io/usdf-fi/hosts/usdf-fi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usdf-fi-hosts.yml
- group: other
  href: https://artifacts.apis.io/usdf-fi/vendors/usdf-fi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usdf-fi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usdf.fi/terms
- group: operate
  title: ''
  type: Support
  url: https://usdf.fi/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usdf.fi/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usdf.fi/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.usdf.fi
- group: docs
  title: ''
  type: APIReference
  url: https://docs.usdf.fi/llms.txt
- group: auth
  href: https://artifacts.apis.io/usdf-fi/authentication/usdf-fi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usdf-fi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/usdf-fi/security/usdf-fi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usdf-fi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usdf-fi/security/usdf-fi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usdf-fi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usdf.fi/
created: '2026-11-27'
description: USDF (the Compute Dollar) is a blockchain‑backed digital currency platform that provides on‑demand compute resources. It offers a wallet‑only access model where users can acquire USDF tokens, redeem them 1:1 for USDG, and spend them on AI model calls, data processing, and other compute services. The platform emphasizes privacy, zero data retention by default, and transparent pricing with no subscription fees. USDF aims to simplify paying for compute by using a stable, tokenized dollar tied to on‑chain assets, enabling developers to integrate compute APIs without traditional account setups.
image: https://usdf.fi/og/home.jpg?v=d21cdc6c9f
json_schemas:
- name: Balance
  property_count: 9
  slug: usdf-fi-balance
- name: ChatCompletionRequest
  property_count: 30
  slug: usdf-fi-chat-completion-request
- name: Generation
  property_count: 1
  slug: usdf-fi-generation
- name: Model
  property_count: 49
  slug: usdf-fi-model
- name: RequestDetail
  property_count: 37
  slug: usdf-fi-request-detail
- name: Reserve
  property_count: 20
  slug: usdf-fi-reserve
jsonld:
- class_count: 105
  name: Usdf Fi Context
  property_count: 533
  slug: usdf-fi-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.usdf.fi.
  name: USDF MCP Server
  slug: usdf-fi-mcp-yml
modified: '2026-11-27'
name: USDF
nav: Providers
network: true
overview: 'USDF publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 50 APIs, including Account API, Agent files API, Agents API, and 47 more. Tagged areas include Compute, Blockchain, Artificial Intelligence, Tokens, and Finance.


  The USDF catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  USDF''s developer surface includes support, documentation, API reference, authentication, and 27 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: USDF API Rules
  rule_count: 61
  severity_counts:
    error: 37
    hint: 0
    info: 5
    warn: 19
  slug: usdf-fi-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 41.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.79
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 71.3
    developer_ergonomics: 39.0
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 50
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: USDF Authentication
  slug: usdf-fi-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: USDF Domain Security
  slug: usdf-fi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: USDF Vulnerability Disclosure
  slug: usdf-fi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: usdf-fi-account-summary
  slug: usdf-fi-account-summary
  url: https://artifacts.apis.io/usdf-fi/skills/usdf-fi-account-summary.md
- name: usdf-fi-auto-top-up
  slug: usdf-fi-auto-top-up
  url: https://artifacts.apis.io/usdf-fi/skills/usdf-fi-auto-top-up.md
- name: usdf-fi-claim-holder-rewards
  slug: usdf-fi-claim-holder-rewards
  url: https://artifacts.apis.io/usdf-fi/skills/usdf-fi-claim-holder-rewards.md
- name: usdf-fi-create-and-claim-link
  slug: usdf-fi-create-and-claim-link
  url: https://artifacts.apis.io/usdf-fi/skills/usdf-fi-create-and-claim-link.md
- name: usdf-fi-reserve-and-accept
  slug: usdf-fi-reserve-and-accept
  url: https://artifacts.apis.io/usdf-fi/skills/usdf-fi-reserve-and-accept.md
slug: usdf-fi
tags:
- Compute
- Blockchain
- Artificial Intelligence
- Tokens
- Finance
website: https://usdf.fi/
---
