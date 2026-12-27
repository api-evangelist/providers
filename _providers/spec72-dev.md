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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Spec72 Agentic Access
  operation_count: 34
  slug: spec72-dev-agentic-access
  summary_line: 34 operations · 29 acting
api_count: 1
apis:
- description: Hosted Streamable HTTP MCP server exposing the Spec72 pre-flight scanners as tools, with a compact profile and an npx stdio bridge; tool calls are paid per call over x402.
  name: Spec72 Security Scanners MCP
  slug: spec72-security-scanners-mcp
- baseURL: https://spec72.dev
  baseurl_source: declared
  description: The Discovery API from Spec72, for discovery.
  name: Spec72 Discovery API
  slug: spec72-dev-discovery-api
- baseURL: https://spec72.dev
  baseurl_source: declared
  description: The Orders API from Spec72, for orders.
  name: Spec72 Orders API
  slug: spec72-dev-orders-api
- baseURL: https://spec72.dev
  baseurl_source: declared
  description: The Pay Guard API from Spec72, for pay guard.
  name: Spec72 Pay Guard API
  slug: spec72-dev-pay-guard-api
- baseURL: https://spec72.dev
  baseurl_source: declared
  description: The Receipts API from Spec72, for receipts.
  name: Spec72 Receipts API
  slug: spec72-dev-receipts-api
- baseURL: https://spec72.dev
  baseurl_source: declared
  description: The Security Scanners API from Spec72, for security scanners.
  name: Spec72 Security Scanners API
  slug: spec72-dev-security-scanners-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/spec72-dev/agentic-access/spec72-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spec72-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/spec72-dev/rate-limits/spec72-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spec72-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spec72-dev/plans/spec72-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spec72-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/spec72-dev/rules/spec72-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/spec72-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/spec72-dev/vocabulary/spec72-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spec72-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/spec72-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spec72-dev/conventions/spec72-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/spec72-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/spec72-dev/conventions/spec72-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spec72-dev-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://spec72.dev/trust/
- group: auth
  title: ''
  type: Security
  url: https://spec72.dev/security/vdp/
- group: auth
  href: https://artifacts.apis.io/spec72-dev/authentication/spec72-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spec72-dev-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://spec72.dev/health
- group: design
  href: https://artifacts.apis.io/spec72-dev/lifecycle/spec72-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spec72-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spec72-dev/errors/spec72-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spec72-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spec72-dev/conformance/spec72-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spec72-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spec72-dev/llms/spec72-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spec72-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/spec72-dev/a2a/spec72-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/spec72-dev-a2a.yml
- group: auth
  href: https://artifacts.apis.io/spec72-dev/well-known/spec72-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/spec72-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/spec72-dev/well-known/spec72-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spec72-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/spec72-dev/hosts/spec72-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spec72-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/spec72-dev/integrations/spec72-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/spec72-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/spec72-dev/vendors/spec72-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spec72-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/spec72-dev/packages/spec72-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/spec72-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/spec72-dev/packages/spec72-dev-packages.yml
  title: ''
  type: Packages
  url: packages/spec72-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/spec72-dev/security/spec72-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spec72-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spec72-dev/security/spec72-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spec72-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spec72-dev/security/spec72-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spec72-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spec72.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://spec72.dev/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://spec72.dev/pricing
- group: operate
  title: ''
  type: Support
  url: https://spec72.dev/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spec72.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spec72.dev/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://spec72.dev/security/flows/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://spec72.dev/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://spec72.dev/privacy
created: '2026-12-24'
description: Spec72 (last-mile agent ops, with the adjacent Opslane brand on the same host) sells pre-flight security checks for autonomous AI agents and human-reviewed reports. Its security scanners (Auto-Scan for MCP configs and SKILL.md files, Pay Guard, Pre-Sign Check, token, address and allowance risk, prompt firewall, output DLP, AI-BOM, MCP drift) are paid per call over x402 v2 in USDC on Base, Polygon or Solana or with prepaid credit, and are exposed both as an HTTP API described by a published OpenAPI and as a hosted Streamable HTTP MCP server with a stdio npm bridge. Human-delivered packs such as Spec72 Lint, Agent Ops Audit and Opslane jobs are orderable by agents over the same API.
image: https://spec72.dev/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at spec72.dev over streamable HTTP; 20 tools listed.
  name: Spec72 Security Scanners MCP
  slug: spec72-security-scanners-mcp
modified: '2026-12-24'
name: Spec72
nav: Providers
network: true
overview: 'Spec72 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Discovery API, Orders API, Pay Guard API, and 3 more. Tagged areas include Company, AI Agents, Security, MCP, and x402.


  The Spec72 catalog on APIs.io includes 1 Spectral governance ruleset.


  Spec72''s developer surface includes authentication, documentation, pricing, support, getting-started guide, and 31 more developer resources.'
plans:
- name: Spec72 Plans Pricing
  plan_count: 38
  slug: spec72-dev-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: Spec72 Rate Limits
  slug: spec72-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Spec72 API Rules
  rule_count: 41
  severity_counts:
    error: 34
    hint: 0
    info: 4
    warn: 3
  slug: spec72-dev-rules
score:
  band: strong
  composite: 55.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.28
      facet: regulatory
      mean: 19.5
      score: 41.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.71
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 57.9
    developer_ergonomics: 45.9
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 41.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Spec72 Authentication
  slug: spec72-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Spec72 Domain Security
  slug: spec72-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Spec72 Vulnerability Disclosure
  slug: spec72-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Spec72 Trust Center
  slug: spec72-dev-trust-center
  summary_line: CSA STAR
skill_count: 2
skills:
- name: spec72-preflight-before-paying
  slug: spec72-dev-preflight-before-paying
  url: https://artifacts.apis.io/spec72-dev/skills/spec72-dev-preflight-before-paying.md
- name: spec72-scan-before-install
  slug: spec72-dev-scan-before-install
  url: https://artifacts.apis.io/spec72-dev/skills/spec72-dev-scan-before-install.md
slug: spec72-dev
tags:
- Company
- AI Agents
- Security
- MCP
- x402
- Payments
- Web3
- Agentic Commerce
website: https://spec72.dev/
---
