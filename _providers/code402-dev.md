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
  - sandbox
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 152
  human_in_the_loop: 0
  name: Code402 Agentic Access
  operation_count: 158
  slug: code402-dev-agentic-access
  summary_line: 158 operations · 152 acting
api_count: 1
apis:
- baseURL: https://hcrb.in
  baseurl_source: declared
  description: The Autonomous API from Code402 — 1 operation(s) for autonomous.
  name: Code402 Autonomous API
  slug: code402-dev-autonomous-api
- baseURL: https://hcrb.in
  baseurl_source: declared
  description: The Fx API from Code402 — 1 operation(s) for fx.
  name: Code402 Fx API
  slug: code402-dev-fx-api
- baseURL: https://hcrb.in
  baseurl_source: declared
  description: The Modules API from Code402 — 4 operation(s) for modules.
  name: Code402 Modules API
  slug: code402-dev-modules-api
- baseURL: https://hcrb.in
  baseurl_source: declared
  description: The Multimodal API from Code402 — 1 operation(s) for multimodal.
  name: Code402 Multimodal API
  slug: code402-dev-multimodal-api
- baseURL: https://hcrb.in
  baseurl_source: declared
  description: The Quota API from Code402 — 1 operation(s) for quota.
  name: Code402 Quota API
  slug: code402-dev-quota-api
- baseURL: https://hcrb.in
  baseurl_source: declared
  description: The Receipt API from Code402 — 2 operation(s) for receipt.
  name: Code402 Receipt API
  slug: code402-dev-receipt-api
- baseURL: https://hcrb.in
  baseurl_source: declared
  description: The Tools API from Code402 — 147 operation(s) for tools.
  name: Code402 Tools API
  slug: code402-dev-tools-api
- baseURL: https://hcrb.in
  baseurl_source: declared
  description: The Webhooks API from Code402 — 1 operation(s) for webhooks.
  name: Code402 Webhooks API
  slug: code402-dev-webhooks-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/code402-dev/capabilities/code402-dev-capability-edges.yml
  title: Code402 Business Capability Map
  type: CapabilityMap
  url: capabilities/code402-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/code402-dev/agentic-access/code402-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/code402-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/code402-dev/rate-limits/code402-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/code402-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/code402-dev/plans/code402-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/code402-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/code402-dev/rules/code402-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/code402-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/code402-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/code402-dev/cli/code402-dev-cli.yml
  title: ''
  type: CLI
  url: cli/code402-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/code402-dev/changelog/code402-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/code402-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/code402-dev/conventions/code402-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/code402-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/code402-dev/conventions/code402-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/code402-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/code402-dev/sandbox/code402-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/code402-dev-sandbox.yml
- group: design
  href: https://artifacts.apis.io/code402-dev/lifecycle/code402-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/code402-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/code402-dev/errors/code402-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/code402-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/code402-dev/conformance/code402-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/code402-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/code402-dev/overlays/code402-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/code402-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/code402-dev/llms/code402-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/code402-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/code402-dev/a2a/code402-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/code402-dev-a2a.yml
- group: build
  href: https://artifacts.apis.io/code402-dev/mcp/code402-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/code402-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/code402-dev/mcp/code402-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/code402-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/code402-dev/well-known/code402-dev-hcrb-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/code402-dev-hcrb-security.txt
- group: auth
  href: https://artifacts.apis.io/code402-dev/well-known/code402-dev-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/code402-dev-api-security.txt
- group: agent
  href: https://artifacts.apis.io/code402-dev/well-known/code402-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/code402-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/code402-dev/hosts/code402-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/code402-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/code402-dev/integrations/code402-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/code402-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/code402-dev/vendors/code402-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/code402-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/code402-dev/packages/code402-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/code402-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/code402-dev/packages/code402-dev-packages.yml
  title: ''
  type: Packages
  url: packages/code402-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/code402-dev/authentication/code402-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/code402-dev-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://code402.dev/
- group: auth
  href: https://artifacts.apis.io/code402-dev/security/code402-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/code402-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/code402-dev/security/code402-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/code402-dev-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://code402.dev/developers
- group: docs
  title: ''
  type: Documentation
  url: https://code402.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://code402.dev/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://code402.dev/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://code402.dev/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://code402.dev/status
- group: operate
  title: ''
  type: Support
  url: https://code402.dev/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/89rat
- group: commercial
  title: ''
  type: TermsOfService
  url: https://code402.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://code402.dev/privacy
- group: auth
  title: ''
  type: Security
  url: https://code402.dev/security/disclosure
- group: commercial
  href: https://artifacts.apis.io/code402-dev/terms/code402-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/code402-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/code402-dev/privacy/code402-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/code402-dev-privacy-policy.yml
created: '2026-11-04'
description: Code402 (code402.dev) is a commerce-checking product operated by Juana Limited (UK Company No. 14043409, Coventry, United Kingdom). It compares supplied order, payment and delivery records to find mismatches - amount, currency, recipient, duplicates and missing evidence - and produces an inspectable JSON exception report for people, software and AI agents. Its API and tools service is HCRB (hcrb.in), a machine-native routing, verification and settlement-orchestration layer offering IBAN, LEI and sanctions checks, Base EIP-3009 settlement and receipts, paid per call via x402, with MCP, A2A and llms.txt discovery. Code402 is non-custodial and is not a bank, clearing house or custodian.
image: https://avatars.githubusercontent.com/u/56400197?v=4
layout: provider
mcp_servers:
- description: 'Identifier format/checksum checks plus scoped market, on-chain and web-read utilities. Each tool states source and assurance limits. Signed receipts attest outputs, not identity, ownership, escrow or '
  name: Code402 MCP Server
  slug: code402
modified: '2026-11-04'
name: Code402
nav: Providers
network: true
overview: 'Code402 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Autonomous API, Fx API, Modules API, and 5 more. Tagged areas include Company, Payments, Reconciliation, x402, and AI Agents.


  The Code402 catalog on APIs.io includes 1 Spectral governance ruleset.


  Code402''s developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, pricing, and 37 more developer resources.'
plans:
- name: Code402 Plans Pricing
  plan_count: 7
  slug: code402-dev-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: Code402 Rate Limits
  slug: code402-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Code402 API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 4
  slug: code402-dev-rules
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 19.5
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.07
  coverage:
    artifact_dirs: 31
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 58.6
    developer_ergonomics: 71.5
    discoverability: 85.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Code402 Authentication
  slug: code402-dev-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Code402 Domain Security
  slug: code402-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Code402 Vulnerability Disclosure
  slug: code402-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: code402-reconcile-payments
  slug: code402-dev-reconcile-payments
  url: https://artifacts.apis.io/code402-dev/skills/code402-dev-reconcile-payments.md
- name: code402-vendor-onboarding-checks
  slug: code402-dev-vendor-onboarding-checks
  url: https://artifacts.apis.io/code402-dev/skills/code402-dev-vendor-onboarding-checks.md
slug: code402-dev
tags:
- Company
- Payments
- Reconciliation
- x402
- AI Agents
- Verification
- MCP
- ISO 20022
website: https://code402.dev/
---
