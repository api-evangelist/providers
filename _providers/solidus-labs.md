---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://tokensniffer.com/api/v2
  baseurl_source: declared
  description: The Address API API from Solidus Labs — 1 operation(s) for address api.
  name: Solidus Labs Address API
  phrasing_intents:
  - id: get-address-results
    intent: Get scam token results for an address
    question: Which scam tokens are linked to a given address?
  phrasing_ops: 1
  slug: solidus-labs-address-api-api
- baseURL: https://tokensniffer.com/api/v2
  baseurl_source: declared
  description: The Corrections API from Solidus Labs — 1 operation(s) for corrections.
  name: Solidus Labs Corrections API
  phrasing_intents:
  - id: list-corrected-tokens
    intent: List tokens un-flagged in the last 24 hours
    question: Which tokens were un-flagged in the last 24 hours?
  phrasing_ops: 1
  slug: solidus-labs-corrections-api
- baseURL: https://tokensniffer.com/api/v2
  baseurl_source: declared
  description: The Latest API from Solidus Labs — 1 operation(s) for latest.
  name: Solidus Labs Latest API
  phrasing_intents:
  - id: getting-started-with-your-api
    intent: List trading pairs created in the last 24 hours
    question: What is the latest trading pair created on a given chain?
  phrasing_ops: 1
  slug: solidus-labs-latest-api
- baseURL: https://tokensniffer.com/api/v2
  baseurl_source: declared
  description: The Scams API from Solidus Labs — 2 operation(s) for scams.
  name: Solidus Labs Scams API
  phrasing_intents:
  - id: get-malicious-addresses
    intent: List scam token deployer addresses
    question: Which addresses deployed scam tokens in the last 24 hours?
  - id: list-tokens-with-malicious-pairs
    intent: List tokens in rug-pulled pairs
    question: Which tokens are in pairs that were rugpulled in the last 24 hours?
  phrasing_ops: 2
  slug: solidus-labs-scams-api
- baseURL: https://tokensniffer.com/api/v2
  baseurl_source: declared
  description: The Token API API from Solidus Labs — 1 operation(s) for token api.
  name: Solidus Labs Token API
  phrasing_intents:
  - id: get-token-results
    intent: Get token information and scam score
    question: Is this token contract a scam?
  phrasing_ops: 1
  slug: solidus-labs-token-api-api
- baseURL: https://tokensniffer.com/api/v2
  baseurl_source: declared
  description: The Webhooks API API from Solidus Labs — 2 operation(s) for webhooks api.
  name: Solidus Labs Webhooks API
  phrasing_intents:
  - id: create-webhook
    intent: Subscribe a callback URL to events
    question: How do I get notified when a token is flagged?
  - id: list-webhooks
    intent: List active webhook subscriptions
    question: Which webhooks am I subscribed to?
  - id: delete-webhook
    intent: Deactivate a webhook subscription
    question: How do I stop a webhook from firing?
  - id: get-webhook
    intent: Get a webhook subscription's details
    question: What callback URL and events does a webhook use?
  - id: update-webhook
    intent: Update a webhook subscription
    question: Can I change the callback URL of an existing webhook?
  phrasing_ops: 5
  slug: solidus-labs-webhooks-api-api
artifact_total: 22
asyncapis:
- description: ''
  name: Solidus Labs Tokensniffer Webhooks
  slug: solidus-labs-tokensniffer-webhooks
collections:
- collection_type: open
  name: Address Address API API
  slug: open-solidus-labs-address-api-api
- collection_type: open
  name: Chain Chain API API
  slug: open-solidus-labs-chain-api-api
- collection_type: open
  name: Token Corrections API
  slug: open-solidus-labs-corrections-api
- collection_type: open
  name: Solidus Labs Latest API
  slug: open-solidus-labs-latest-api
- collection_type: open
  name: Solidus Labs Scams API
  slug: open-solidus-labs-scams-api
- collection_type: open
  name: Token Token API API
  slug: open-solidus-labs-token-api-api
- collection_type: open
  name: Webhooks Webhooks API API
  slug: open-solidus-labs-webhooks-api-api
common:
- group: other
  href: https://artifacts.apis.io/solidus-labs/capabilities/solidus-labs-capability-edges.yml
  title: Solidus Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/solidus-labs-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/solidus-labs/overlays/solidus-labs-tokensniffer-addresses-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/solidus-labs-tokensniffer-addresses-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/solidus-labs/security/solidus-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solidus-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.soliduslabs.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.soliduslabs.com/tokensniffer/api
- group: docs
  title: ''
  type: Documentation
  url: https://tokensniffer.readme.io/
- group: docs
  title: ''
  type: APIReference
  url: https://tokensniffer.readme.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://tokensniffer.readme.io/reference/introduction
- group: operate
  title: ''
  type: Support
  url: https://www.soliduslabs.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.soliduslabs.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SolidusLabsExternal
- group: commercial
  title: ''
  type: Pricing
  url: https://www.soliduslabs.com/tokensniffer/api
- group: start
  title: ''
  type: SignUp
  url: https://www.soliduslabs.com/tokensniffer/api
- group: start
  title: ''
  type: Login
  url: https://dashboard.prod-us-east-1.soliduslabs.app/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.soliduslabs.com/legal#terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.soliduslabs.com/legal#privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.soliduslabs.com/clients/digital-assets
- group: operate
  title: ''
  type: FAQ
  url: https://tokensniffer.readme.io/reference/faq
- group: auth
  href: https://artifacts.apis.io/solidus-labs/authentication/solidus-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solidus-labs-authentication.yml
- group: agent
  href: https://artifacts.apis.io/solidus-labs/llms/solidus-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solidus-labs-llms.txt
- group: design
  href: https://artifacts.apis.io/solidus-labs/conventions/solidus-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/solidus-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/solidus-labs/errors/solidus-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/solidus-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/solidus-labs/lifecycle/solidus-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/solidus-labs-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/solidus-labs/changelog/solidus-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/solidus-labs-changelog.yml
- group: operate
  href: https://artifacts.apis.io/solidus-labs/rate-limits/solidus-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/solidus-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/solidus-labs/plans/solidus-labs-plans.yml
  title: ''
  type: Plans
  url: plans/solidus-labs-plans.yml
- group: build
  href: https://artifacts.apis.io/solidus-labs/packages/solidus-labs-packages.yml
  title: ''
  type: Packages
  url: packages/solidus-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/solidus-labs/packages/solidus-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/solidus-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/solidus-labs/cli/solidus-labs-cli.yml
  title: ''
  type: CLI
  url: cli/solidus-labs-cli.yml
- group: design
  href: https://artifacts.apis.io/solidus-labs/components/solidus-labs-components.yml
  title: ''
  type: Components
  url: components/solidus-labs-components.yml
- group: design
  href: https://artifacts.apis.io/solidus-labs/vocabulary/solidus-labs-exploit-types.yml
  title: ''
  type: Vocabulary
  url: vocabulary/solidus-labs-exploit-types.yml
- group: design
  href: https://artifacts.apis.io/solidus-labs/conformance/solidus-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solidus-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/solidus-labs/asyncapi/solidus-labs-tokensniffer-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/solidus-labs-tokensniffer-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/solidus-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/solidus-labs/mcp/solidus-labs-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/solidus-labs-mcp.yml
- group: build
  href: https://artifacts.apis.io/solidus-labs/mcp/solidus-labs-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/solidus-labs-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/solidus-labs/compliance/solidus-labs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/solidus-labs-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/soliduslabsexternal/tokensniffer-skills
created: '2026-08-05'
description: 'Solidus Labs is a crypto-native market-integrity and compliance technology company founded in 2018 by former Goldman Sachs engineers, headquartered in New York with offices in Tel Aviv and London. Its HALO platform is a unified compliance control hub spanning eight modules — Trade Surveillance, Transaction Monitoring, Stablecoin Monitoring, Token Monitoring, Execution Quality, Case Management, Agentic-AI Workflows and Professional Services — used by regulated exchanges, broker-dealers, market makers, custodians, OTC desks, stablecoin issuers and regulators across digital assets, derivatives, equities and fixed income. The publicly documented developer surface is the TokenSniffer API, the programmatic face of Solidus Labs'' Token Monitoring module: a key-authenticated REST API over smart-contract scam detection, the TokenSniffer "Smell Test" risk score, malicious token/pair/address feeds across 15+ chains, and a v3 webhook subscription API for real-time scam and rug-pull notifications.
  The HALO platform itself is delivered to contracted customers through regional dashboards and is not publicly documented.'
finops:
- has_sources: true
  method: derived
  name: Solidus Labs Finops
  primary_unit: 500 smell tests per day
  service_category: ''
  slug: solidus-labs-finops
  template: false
image: https://cdn.prod.website-files.com/5dc2e688a258f6237d614aa3/6a554a304e638b073bec090e_Logo%20Icon%20dark%20on%20yellow.png
layout: provider
modified: '2026-09-16'
name: Solidus Labs
nav: Providers
network: true
overview: 'Solidus Labs publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Address API, Corrections API, Latest API, and 3 more. Tagged areas include Company, Compliance, RegTech, Trade Surveillance, and Market Integrity.


  The Solidus Labs catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Solidus Labs'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Solidus Labs Plans
  plan_count: 2
  slug: solidus-labs-plans
- name: Solidus Labs Price Estimates
  plan_count: 0
  slug: solidus-labs-price-estimates
random_paper: 34
rate_limits:
- limit_count: 5
  name: Solidus Labs Rate Limits
  slug: solidus-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Solidus Labs API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: solidus-labs-rules
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.62
  coverage:
    artifact_dirs: 38
    catalog_earned: 72.5
    catalog_earned_first_party: 25.0
    catalog_gap: 42.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 47.0
    contract_quality: 69.8
    developer_ergonomics: 79.1
    discoverability: 78.6
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 68.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/solidus-labs/solidus-labs-2026-08-17T080424.png
security:
- kind: authentication
  name: Solidus Labs Authentication
  slug: solidus-labs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Solidus Labs Domain Security
  slug: solidus-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: tokensniffer-api
  slug: solidus-labs-tokensniffer-api
  url: https://artifacts.apis.io/solidus-labs/skills/solidus-labs-tokensniffer-api.md
slug: solidus-labs
tags:
- Company
- Compliance
- RegTech
- Trade Surveillance
- Market Integrity
- Transaction Monitoring
- Digital Assets
- Cryptocurrency
- Blockchain
- Token Security
- Scam Detection
- Smart Contracts
- AML
- Web3
- DeFi
website: https://www.soliduslabs.com/
---
