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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 2
  name: CipherOwl Agentic Access
  operation_count: 16
  slug: cipherowl-agentic-access
  summary_line: 16 operations · 4 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://svc.cipherowl.ai
  baseurl_source: declared
  description: Query blockchain balances and supported chain metadata across multiple networks.
  name: CipherOwl Onchain Service API
  phrasing_intents:
  - id: OnChainService_BatchGetBalance
    intent: Get balances for many addresses at once
    question: How do I check the balances of up to 100 addresses on one chain in a single request?
  - id: OnChainService_GetBalance
    intent: Get the balance of one address
    question: What is the native balance and token holdings of a single address on a chain?
  - id: OnChainService_GetSupportedChains
    intent: List supported blockchains
    question: Which blockchain networks does the onchain service support?
  phrasing_ops: 3
  slug: cipherowl-onchain-service-api
- baseURL: https://svc.cipherowl.ai
  baseurl_source: declared
  description: Manage organization-scoped screening overrides (allowlists and denylists) for blockchain addresses.
  name: CipherOwl Private Data API
  phrasing_intents:
  - id: PrivateDataService_DeleteEntry
    intent: Delete a private data override
    question: How do I remove a private data override?
  - id: PrivateDataService_GetEntry
    intent: Get a private data override
    question: Is there a private data override on a given address?
  - id: PrivateDataService_ListEntriesForChain
    intent: List private data overrides on a chain
    question: Which addresses have private data overrides on a chain?
  - id: PrivateDataService_UpsertEntry
    intent: Set or update a private data override
    question: How do I add a private data override for an address?
  phrasing_ops: 4
  slug: cipherowl-private-data-api-api
- baseURL: https://svc.cipherowl.ai
  baseurl_source: declared
  description: Screen blockchain addresses for risk, retrieve risk reasons, breakdowns, scores, and generate reports.
  name: CipherOwl SRR API
  phrasing_intents:
  - id: graph_api
    intent: Get a risk flow diagram for an address
    question: How do I see how funds move between an address and risky entities?
  - id: risk_assessment_api
    intent: Get a narrative risk assessment report
    question: Can I get a human-readable risk report for an address?
  - id: RiskReasonService_GetAddressRiskBreakdown2
    intent: Get an at-a-glance risk breakdown
    question: Which risk categories does an address score on, and are they direct or indirect?
  - id: RiskReasonService_GetAddressRiskReasonDetail
    intent: Get the full evidence behind a risk
    question: What transaction paths connect an address to risky entities?
  - id: RiskReasonService_GetAddressRiskScore
    intent: Get a numeric risk score for an address
    question: How risky is an address on a 0–100 scale?
  - id: RiskReasonService_GetChainCapabilities
    intent: List which SRR capabilities a chain supports
    question: Which CipherOwl capabilities are available for a given chain?
  - id: sar_report_api
    intent: Generate a draft SAR narrative
    question: Can I draft a Suspicious Activity Report narrative for an address?
  - id: ScreenService_BatchScreenAddresses
    intent: Screen many addresses at once
    question: Can I screen a whole watchlist of addresses in one request?
  phrasing_ops: 9
  slug: cipherowl-srr-api-api
arazzos:
- description: Screen a blockchain address, and when it is risky, drill down through score, breakdown, and path-level evidence, then generate an analyst-ready risk assessment. Seeded with co-sandbox test values so a
  name: CipherOwl SRR Investigation Funnel
  slug: cipherowl-srr-investigation
artifact_total: 21
collections:
- collection_type: open
  name: CipherOwl Onchain Service API
  slug: open-cipherowl-onchain-service-api
- collection_type: open
  name: CipherOwl Onchain Service Private Data API API
  slug: open-cipherowl-private-data-api-api
- collection_type: open
  name: CipherOwl Onchain Service SRR API API
  slug: open-cipherowl-srr-api-api
common:
- group: commercial
  href: https://artifacts.apis.io/cipherowl/plans/cipherowl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cipherowl-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/cipherowl/capabilities/cipherowl-capability-edges.yml
  title: CipherOwl Business Capability Map
  type: CapabilityMap
  url: capabilities/cipherowl-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://cipherowl.ai
- group: other
  href: https://artifacts.apis.io/cipherowl/overlays/cipherowl-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cipherowl-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://readme.cipherowl.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://readme.cipherowl.ai/reference/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://readme.cipherowl.ai/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://readme.cipherowl.ai/reference/build-a-client
- group: operate
  title: ''
  type: Support
  url: https://readme.cipherowl.ai/reference/support
- group: company
  title: ''
  type: Blog
  url: https://cipherowl.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cipherowl-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://cipherowl.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.cipherowl.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cipherowl.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cipherowl.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cipherowl.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://readme.cipherowl.ai/reference/release-notes
- group: agent
  href: https://artifacts.apis.io/cipherowl/llms/cipherowl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cipherowl-llms.txt
- group: agent
  href: https://artifacts.apis.io/cipherowl/well-known/cipherowl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cipherowl-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cipherowl/well-known/cipherowl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cipherowl-security.txt
- group: build
  href: https://artifacts.apis.io/cipherowl/packages/cipherowl-packages.yml
  title: ''
  type: Packages
  url: packages/cipherowl-packages.yml
- group: build
  href: https://artifacts.apis.io/cipherowl/cli/cipherowl-cli.yml
  title: ''
  type: CLI
  url: cli/cipherowl-cli.yml
- group: agent
  href: https://artifacts.apis.io/cipherowl/mcp/cipherowl-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cipherowl-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cipherowl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cipherowl/lifecycle/cipherowl-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cipherowl-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cipherowl/lifecycle/cipherowl-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cipherowl-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cipherowl/conformance/cipherowl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cipherowl-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://cipherowl.com/trust
- group: auth
  href: https://artifacts.apis.io/cipherowl/security/cipherowl-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cipherowl-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cipherowl/authentication/cipherowl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cipherowl-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cipherowl/security/cipherowl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cipherowl-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cipherowl/security/cipherowl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cipherowl-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://cipherowl.com/trust
- group: agent
  href: https://artifacts.apis.io/cipherowl/agentic-access/cipherowl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cipherowl-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cipherowl/terms/cipherowl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cipherowl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cipherowl/privacy/cipherowl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cipherowl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cipherowl/compliance/cipherowl-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cipherowl-compliance.yml
- group: other
  href: https://artifacts.apis.io/cipherowl/eligibility/cipherowl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cipherowl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cipherowl/ai-preferences/cipherowl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cipherowl-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cipherowl/data-license/cipherowl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cipherowl-data-license.yml
created: '2026-07-17'
description: 'CipherOwl provides AI-powered security and compliance for institutional stablecoins and digital assets. Its Screening, Risk & Reporting (SRR) API turns a blockchain address into a compliance decision: real-time sanctions and risk screening, deterministic 0-100 risk scoring, categorized risk breakdowns, path-level exposure evidence (including cross-chain), and analyst-ready risk assessment, SAR, and risk-flow-graph reports across Bitcoin, EVM, Tron, Solana, XRP and more. The platform also offers an Onchain balance service and a Private Data override service, an OwlTrace research experience, a Strix AI investigation agent, and a first-party CLI (cipherowl-sr3) that doubles as a Model Context Protocol server. Authentication is OAuth 2.0 client-credentials.'
finops:
- has_sources: true
  method: derived
  name: CipherOwl Finops
  primary_unit: credits
  service_category: ''
  slug: cipherowl-finops
  template: false
image: https://cipherowl.com/og.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 8 tools listed.
  name: CipherOwl MCP Server
  slug: cipherowl-sr3
modified: '2026-09-16'
name: CipherOwl
nav: Providers
network: true
overview: 'CipherOwl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Onchain Service API, Private Data API, and SRR API. Tagged areas include Blockchain, Compliance, Cryptocurrency, Security, and Risk Management.


  The CipherOwl catalog on APIs.io includes 1 Spectral governance ruleset.


  CipherOwl''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 33 more developer resources.'
plans:
- name: CipherOwl Plans Pricing
  plan_count: 5
  slug: cipherowl-plans-pricing
- name: CipherOwl Price Estimates
  plan_count: 0
  slug: cipherowl-price-estimates
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: CipherOwl API Rules
  rule_count: 52
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 4
  slug: cipherowl-rules
score:
  band: exemplar
  composite: 67.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 58.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.15
  coverage:
    artifact_dirs: 41
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 51.8
    developer_ergonomics: 56.4
    discoverability: 71.7
    operational_transparency: 42.9
  previous_composite: 67.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/cipherowl/cipherowl-2026-07-25T205400.png
security:
- kind: authentication
  name: CipherOwl Authentication
  slug: cipherowl-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CipherOwl Domain Security
  slug: cipherowl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CipherOwl Vulnerability Disclosure
  slug: cipherowl-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: CipherOwl Trust Center
  slug: cipherowl-trust-center
  summary_line: SOC 2 Type II
skill_count: 4
skills:
- name: Authenticate to the CipherOwl API
  slug: cipherowl-authenticate
  url: https://artifacts.apis.io/cipherowl/skills/cipherowl-authenticate.md
- name: Investigate a risky address and generate a report
  slug: cipherowl-investigate-and-report
  url: https://artifacts.apis.io/cipherowl/skills/cipherowl-investigate-and-report.md
- name: Manage private-data address overrides
  slug: cipherowl-manage-overrides
  url: https://artifacts.apis.io/cipherowl/skills/cipherowl-manage-overrides.md
- name: Screen a blockchain address at the gate
  slug: cipherowl-screen-address
  url: https://artifacts.apis.io/cipherowl/skills/cipherowl-screen-address.md
slug: cipherowl
tags:
- Blockchain
- Compliance
- Cryptocurrency
- Security
- Risk Management
- Sanctions Screening
- AML
- Digital Assets
- Stablecoins
- Web3
website: https://cipherowl.ai
---
