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
    agent_card: false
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Halliday Agentic Access
  operation_count: 16
  slug: halliday-agentic-access
  summary_line: 16 operations · 7 acting
api_count: 1
apis:
- baseURL: https://v2.prod.halliday.xyz
  baseurl_source: declared
  conformant_ops: 0
  description: Asset information, discovery, and supported asset pairs
  name: Halliday Assets API
  phrasing_intents:
  - id: getAssets
    intent: Get details about supported assets
    question: What metadata and chain information does each supported asset have?
  - id: getInputAssets
    intent: Find assets I can pay with for an output
    question: Which assets can I use to pay for a given output asset?
  - id: getOutputAssets
    intent: Find assets I can receive for an input
    question: What outputs can I receive for a given input asset?
  phrasing_ops: 3
  slug: halliday-assets-api
- baseURL: https://v2.prod.halliday.xyz
  baseurl_source: declared
  conformant_ops: 0
  description: Blockchain network information and configuration
  name: Halliday Chains API
  phrasing_intents:
  - id: getChains
    intent: List supported blockchain networks
    question: Which blockchain networks does Halliday support for payments?
  phrasing_ops: 1
  slug: halliday-chains-api
- baseURL: https://v2.prod.halliday.xyz
  baseurl_source: declared
  description: Core payment operations including quotes, confirmation, and status tracking
  name: Halliday Payments API
  phrasing_intents:
  - id: getPaymentStatus
    intent: Check a payment's status
    question: Has my payment gone through yet?
  - id: getPaymentHistory
    intent: List a user's payment history
    question: Which payments has a given owner address made?
  - id: getPaymentQuotes
    intent: Get quotes for a payment
    question: How much will it cost to send a fixed amount of crypto to a recipient?
  - id: confirmPayment
    intent: Confirm a payment and get funding instructions
    question: How do I confirm a quoted payment and get deposit instructions?
  - id: withdrawPayment
    intent: Request a payment withdrawal
    question: How do I return funds to the owner when a payment fails?
  - id: withdrawPaymentConfirm
    intent: Confirm a withdrawal request
    question: How do I actually execute a withdrawal request once it's signed?
  - id: getPaymentBalances
    intent: Get wallet balances for a payment
    question: What balances do the wallets tied to a payment hold?
  phrasing_ops: 7
  slug: halliday-payments-api
- baseURL: https://v2.prod.halliday.xyz
  baseurl_source: declared
  description: Register HTTPS endpoints to receive signed notifications when a workflow reaches a terminal state, instead of polling for status. You subscribe to one or more event types per webhook. | Event type | F
  name: Halliday Webhooks API
  phrasing_intents:
  - id: registerWebhook
    intent: Register a webhook for terminal events
    question: How do I get notified when a workflow reaches a terminal state?
  - id: listWebhooks
    intent: List my webhook endpoints
    question: Which webhook URLs have I registered for event notifications?
  - id: updateWebhook
    intent: Update a webhook's URL or auth header
    question: Can I change the receiver URL of an existing webhook?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop receiving events for a webhook?
  - id: rotateWebhookSecret
    intent: Rotate a webhook's signing secret
    question: How do I rotate the signing secret on a webhook?
  phrasing_ops: 5
  slug: halliday-webhooks-api
artifact_total: 14
asyncapis:
- description: ''
  name: Halliday Webhooks
  slug: halliday-webhooks
collections:
- collection_type: open
  name: Halliday API V2 Assets API
  slug: open-halliday-assets-api
- collection_type: open
  name: Halliday API V2 Assets Chains API
  slug: open-halliday-chains-api
- collection_type: open
  name: Halliday API V2 Assets Payments API
  slug: open-halliday-payments-api
- collection_type: open
  name: Halliday API V2 Assets Webhooks API
  slug: open-halliday-webhooks-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.halliday.xyz/rss/
- group: other
  href: https://artifacts.apis.io/halliday/capabilities/halliday-capability-edges.yml
  title: Halliday Business Capability Map
  type: CapabilityMap
  url: capabilities/halliday-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.halliday.xyz/
- group: docs
  href: https://artifacts.apis.io/halliday/openapi/_original/halliday-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/halliday-openapi-original.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.halliday.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.halliday.xyz
- group: docs
  title: ''
  type: APIReference
  url: https://docs.halliday.xyz/pages/halliday-api-docs.md
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.halliday.xyz/pages/api-quickstart.md
- group: operate
  title: ''
  type: Support
  url: https://halliday.xyz/contact
- group: company
  title: ''
  type: Blog
  url: https://blog.halliday.xyz
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HallidayInc
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.halliday.xyz/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://halliday.xyz/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://halliday.xyz/legal/privacy-policy
- group: start
  title: ''
  type: Sandbox
  url: https://demo.halliday.xyz/
- group: auth
  title: ''
  type: Compliance
  url: https://docs.halliday.xyz/pages/compliance-security.md
- group: auth
  href: https://artifacts.apis.io/halliday/authentication/halliday-authentication.yml
  title: ''
  type: Authentication
  url: authentication/halliday-authentication.yml
- group: agent
  href: https://artifacts.apis.io/halliday/agentic-access/halliday-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/halliday-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/halliday/security/halliday-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/halliday-domain-security.yml
- group: build
  href: https://artifacts.apis.io/halliday/packages/halliday-packages.yml
  title: ''
  type: Packages
  url: packages/halliday-packages.yml
- group: build
  href: https://artifacts.apis.io/halliday/packages/halliday-packages.yml
  title: ''
  type: SDKs
  url: packages/halliday-packages.yml
- group: agent
  href: https://artifacts.apis.io/halliday/mcp/halliday-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/halliday-mcp.yml
- group: agent
  href: https://artifacts.apis.io/halliday/llms/halliday-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/halliday-llms.txt
- group: other
  href: https://artifacts.apis.io/halliday/overlays/halliday-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/halliday-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/halliday/conformance/halliday-conformance.yml
  title: ''
  type: Conformance
  url: conformance/halliday-conformance.yml
- group: design
  href: https://artifacts.apis.io/halliday/errors/halliday-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/halliday-problem-types.yml
- group: design
  href: https://artifacts.apis.io/halliday/lifecycle/halliday-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/halliday-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/halliday/conventions/halliday-conventions.yml
  title: ''
  type: Conventions
  url: conventions/halliday-conventions.yml
- group: design
  href: https://artifacts.apis.io/halliday/components/halliday-components.yml
  title: ''
  type: Components
  url: components/halliday-components.yml
- group: design
  href: https://artifacts.apis.io/halliday/data-model/halliday-data-model.yml
  title: ''
  type: DataModel
  url: data-model/halliday-data-model.yml
- group: design
  href: https://artifacts.apis.io/halliday/asyncapi/halliday-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/halliday-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/halliday/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/halliday/terms/halliday-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/halliday-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/halliday/privacy/halliday-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/halliday-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/halliday/eligibility/halliday-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/halliday-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/halliday/ai-preferences/halliday-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/halliday-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/halliday/data-license/halliday-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/halliday-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hallidayinc/HallidayCodexPlugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hallidayinc/HallidayClaudePlugin
created: '2026-07-17'
description: Halliday is a web3 payments and agentic-workflow company (a16z crypto Series A) building the end-to-end onchain deposit platform. Its Agentic Workflow Protocol (AWP) lets developers compose high-level, AI-executable workflows behind immutable guardrails without writing smart-contract code. The flagship product, Halliday Payments, is a unified cross-chain payments API and drop-in widget that lets users onramp from fiat, bridge, and swap to acquire any asset on any chain in a fully self-custodial way, routing intelligently across onramps (MoonPay, Transak, Stripe), swaps, and bridges. The Halliday API V2 (https://v2.prod.halliday.xyz) exposes chains, assets, quotes, payments, balances, withdrawals, and signed workflow webhooks, authenticated with publishable API keys, alongside JS/React/React Native SDKs and a published Claude Code integration skill.
image: https://halliday.xyz/opengraph-image
layout: provider
modified: '2026-10-06'
name: Halliday
nav: Providers
network: true
overview: 'Halliday publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Assets API, Chains API, Payments API, and 1 more. Tagged areas include Company, Payments, Cryptocurrency, Blockchain, and Web3.


  The Halliday catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Halliday''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, sandbox, and 32 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Halliday API Rules
  rule_count: 66
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 4
  slug: halliday-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 19.5
      score: 21.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.91
  coverage:
    artifact_dirs: 39
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 66.6
    developer_ergonomics: 76.7
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/halliday/halliday-2026-07-25T220546.png
security:
- kind: authentication
  name: Halliday Authentication
  slug: halliday-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Halliday Domain Security
  slug: halliday-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: halliday
  slug: halliday-payments
  url: https://artifacts.apis.io/halliday/skills/halliday-payments.md
slug: halliday
tags:
- Company
- Payments
- Cryptocurrency
- Blockchain
- Web3
- On-Ramp
- Swap
- DeFi
- Agentic Workflows
- Fintech
website: https://www.halliday.xyz/
---
