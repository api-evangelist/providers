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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Curbi Agentic Access
  operation_count: 8
  slug: curbi-io-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.curbi.io
  baseurl_source: declared
  description: HTTP API that checks one reply or a batch of replies against a caller-supplied policy (prices, forbidden phrases, discounts, action records) and returns deterministic findings with exact text spans. P
  name: Curbi Check API
  slug: curbi-check-api
- description: Hosted read-only MCP server over Streamable HTTP exposing policy checking, policy validation and lint, documentation search and fetch, regression export, and offline proof-bundle verification. No priv
  name: Curbi Public MCP Server
  slug: curbi-public-mcp
- baseURL: https://api.curbi.io
  baseurl_source: declared
  description: The Budget API from Curbi, for budget.
  name: Curbi Budget API
  slug: curbi-io-budget-api
- baseURL: https://api.curbi.io
  baseurl_source: declared
  description: The Check Records API from Curbi, for check records.
  name: Curbi Check Records API
  slug: curbi-io-check-records-api
- baseURL: https://api.curbi.io
  baseurl_source: declared
  description: The Usage API from Curbi, for usage.
  name: Curbi Usage API
  slug: curbi-io-usage-api
- baseURL: https://api.curbi.io
  baseurl_source: declared
  description: The .well Known API from Curbi, for .well known.
  name: Curbi .well Known API
  slug: curbi-io-well-known-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/curbi-io/agentic-access/curbi-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/curbi-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/curbi-io/rate-limits/curbi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/curbi-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/curbi-io/plans/curbi-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/curbi-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/curbi-io/rules/curbi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/curbi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/curbi-io/json-ld/curbi-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/curbi-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/curbi-io/vocabulary/curbi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/curbi-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/curbi-io/data-model/curbi-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/curbi-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/curbi-io/cli/curbi-io-cli.yml
  title: ''
  type: CLI
  url: cli/curbi-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/curbi-io/changelog/curbi-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/curbi-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/curbi-io/conventions/curbi-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/curbi-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/curbi-io/conventions/curbi-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/curbi-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/curbi-io/sandbox/curbi-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/curbi-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/curbi-io/security/curbi-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/curbi-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/curbi-io/lifecycle/curbi-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/curbi-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/curbi-io/errors/curbi-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/curbi-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/curbi-io/errors/curbi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/curbi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/curbi-io/conformance/curbi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/curbi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/curbi-io/llms/curbi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/curbi-io-llms.txt
- group: build
  href: https://artifacts.apis.io/curbi-io/mcp/curbi-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/curbi-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/curbi-io/mcp/curbi-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/curbi-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/curbi-io/well-known/curbi-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/curbi-io-security.txt
- group: agent
  href: https://artifacts.apis.io/curbi-io/well-known/curbi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/curbi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/curbi-io/hosts/curbi-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/curbi-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/curbi-io/integrations/curbi-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/curbi-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/curbi-io/vendors/curbi-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/curbi-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/curbi-io/packages/curbi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/curbi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/curbi-io/packages/curbi-io-packages.yml
  title: ''
  type: Packages
  url: packages/curbi-io-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://curbi.io/sandbox/
- group: auth
  href: https://artifacts.apis.io/curbi-io/authentication/curbi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/curbi-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/curbi-io/security/curbi-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/curbi-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/curbi-io/security/curbi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curbi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://curbi.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://curbi.io/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://curbi.io/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://curbi.io/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://curbi.io/connect/install/
- group: operate
  title: ''
  type: Support
  url: https://curbi.io/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Curbi-Inc
- group: commercial
  title: ''
  type: Pricing
  url: https://curbi.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://curbi.io/register/
- group: start
  title: ''
  type: Login
  url: https://curbi.io/signin/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://curbi.io/legal/#terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://curbi.io/legal/#privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://curbi.io/changelog/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://curbi.io/legal/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://curbi.io/legal/
created: '2026-12-24'
description: 'Curbi (Curbi, Inc.) builds deterministic checking tools for developers and AI agents: it checks an agent''s reply or claim against explicitly configured rules (prices, forbidden phrases, discounts, and caller-supplied action/outcome records), verifies signed Proof of Action Protocol (PAP) receipts offline against caller-trusted keys, and turns failures into runnable regression tests. It offers a public rate-limited Check API, a metered managed Check API with usage and budget endpoints, a read-only public MCP server, an MIT-licensed local checker and CLI, a GitHub Action, and framework connectors for the Vercel AI SDK, LangChain and LlamaIndex.'
image: https://curbi.io/assets/brand/locked-silver/curbi-social.png
json_schemas:
- name: Curbi Check policy v1
  property_count: 7
  slug: curbi-io-policy-v1
jsonld:
- class_count: 12
  name: Curbi Io Context
  property_count: 24
  slug: curbi-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.curbi.io over streamable HTTP; 6 tools listed.
  name: Curbi MCP Server
  slug: curbi-public
modified: '2026-12-24'
name: Curbi
nav: Providers
network: true
overview: 'Curbi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Check API, Budget API, Check Records API, and 3 more. Tagged areas include Company, AI Agents, Policy Checks, Guardrails, and Verification.


  The Curbi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Curbi''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 39 more developer resources.'
plans:
- name: Curbi Plans Pricing
  plan_count: 4
  slug: curbi-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Curbi Rate Limits
  slug: curbi-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Curbi API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: curbi-io-rules
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.48
      facet: regulatory
      mean: 15.1
      score: 38.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.12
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
    contract_quality: 68.4
    developer_ergonomics: 76.7
    discoverability: 85.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Curbi Authentication
  slug: curbi-io-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Curbi Domain Security
  slug: curbi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Curbi Vulnerability Disclosure
  slug: curbi-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: curbi-io
tags:
- Company
- AI Agents
- Policy Checks
- Guardrails
- Verification
- MCP
- Developer Tools
- Receipts
website: https://curbi.io/
---
