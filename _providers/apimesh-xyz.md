---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Live, free, unauthenticated endpoint behind the agentsmd wedge: POST /normalize accepts {source_format, content, targets} and returns {files, warnings, detected_formats}, converting between AGENTS.md,'
  name: agentsmd (agentcontext) API
  slug: agentsmd-agentcontext-api
- description: 'Live, free, unauthenticated endpoint behind the stripesig wedge: POST /check accepts {provider (stripe|github|slack|shopify), secret, raw_body, headers, tolerance_seconds?}, recomputes the provider''s '
  name: stripesig Webhook Signature Debugger API
  slug: stripesig-webhook-signature-debugger-api
- description: '@mbeato/apimesh-mcp-server (npm, v1.8.2, 2026-04-26; io.github.mbeato/apimesh in the official MCP registry) — a local stdio MCP server with 76 tools (74 web-analysis tools plus wallet_usage and wallet'
  name: APIMesh MCP Server
  slug: apimesh-mcp-server
- baseURL: https://email-verify.apimesh.xyz
  baseurl_source: declared
  description: The APIMesh API from APIMesh — 1 operation(s) for apimesh.
  name: APIMesh API Mesh API
  phrasing_intents:
  - id: getRoot
    intent: Get API info and available endpoints
    question: What endpoints does API Mesh expose?
  phrasing_ops: 1
  slug: apimesh-xyz-apimesh-api
- baseURL: https://email-verify.apimesh.xyz
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from APIMesh — 1 operation(s) for health.
  name: APIMesh Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the service health
    question: Is the service up right now?
  phrasing_ops: 1
  slug: apimesh-xyz-health-api
- baseURL: https://email-verify.apimesh.xyz
  baseurl_source: declared
  description: The Preview API from APIMesh — 1 operation(s) for preview.
  name: APIMesh Preview API
  phrasing_intents:
  - id: getPreview
    intent: Get a free preview of web analysis results
    question: Can I try web analysis without paying?
  phrasing_ops: 1
  slug: apimesh-xyz-preview-api
artifact_total: 13
common:
- group: company
  title: ''
  type: Website
  url: https://apimesh.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/mbeato/APIMesh#readme
- group: docs
  title: ''
  type: APIReference
  url: https://apimesh.xyz/.well-known/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/mbeato/APIMesh#quick-start
- group: operate
  title: ''
  type: Support
  url: https://github.com/mbeato/APIMesh/issues
- group: build
  title: ''
  type: GitHub
  url: https://github.com/mbeato
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/mbeato/APIMesh
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/mbeato/APIMesh/blob/main/.planning/ROADMAP.md
- group: commercial
  title: Per-call price list (README)
  type: Pricing
  url: https://github.com/mbeato/APIMesh#all-apis
- group: start
  title: ''
  type: SignUp
  url: https://apimesh.xyz/signup
- group: start
  title: ''
  type: Login
  url: https://apimesh.xyz/login
- group: start
  title: ''
  type: Console
  url: https://apimesh.xyz/dashboard
- group: other
  title: agentsmd live demo
  type: Playground
  url: https://agentsmd.apimesh.xyz/
- group: other
  title: stripesig live demo
  type: Playground
  url: https://stripesig.apimesh.xyz/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apimesh.xyz/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apimesh.xyz/legal/privacy
- group: commercial
  title: Acceptable Use Policy
  type: Legal
  url: https://apimesh.xyz/legal/acceptable-use
- group: commercial
  title: Refund and Credit Policy
  type: Legal
  url: https://apimesh.xyz/legal/refund
- group: commercial
  title: Cookie Disclosure
  type: Legal
  url: https://apimesh.xyz/legal/cookies
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://apimesh.xyz/legal/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://apimesh.xyz/legal/abuse
- group: other
  href: https://artifacts.apis.io/apimesh-xyz/a2a/apimesh-xyz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/apimesh-xyz-a2a.yml
- group: other
  title: A2A agent card (provider-hosted)
  type: AgentCard
  url: https://apimesh.xyz/.well-known/agent-card.json
- group: agent
  href: https://artifacts.apis.io/apimesh-xyz/well-known/apimesh-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apimesh-xyz-well-known.yml
- group: agent
  href: https://artifacts.apis.io/apimesh-xyz/llms/apimesh-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apimesh-xyz-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://apimesh.xyz/llms.txt
- group: agent
  href: https://artifacts.apis.io/apimesh-xyz/mcp/apimesh-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apimesh-xyz-mcp.yml
- group: build
  href: https://artifacts.apis.io/apimesh-xyz/mcp/apimesh-xyz-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/apimesh-xyz-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/apimesh-xyz/packages/apimesh-xyz-packages.yml
  title: ''
  type: Packages
  url: packages/apimesh-xyz-packages.yml
- group: build
  href: https://artifacts.apis.io/apimesh-xyz/packages/apimesh-xyz-packages.yml
  title: ''
  type: SDKs
  url: packages/apimesh-xyz-packages.yml
- group: build
  href: https://artifacts.apis.io/apimesh-xyz/cli/apimesh-xyz-cli.yml
  title: ''
  type: CLI
  url: cli/apimesh-xyz-cli.yml
- group: other
  href: https://artifacts.apis.io/apimesh-xyz/overlays/apimesh-xyz-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/apimesh-xyz-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/apimesh-xyz/conformance/apimesh-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apimesh-xyz-conformance.yml
- group: design
  href: https://artifacts.apis.io/apimesh-xyz/errors/apimesh-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apimesh-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apimesh-xyz/lifecycle/apimesh-xyz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apimesh-xyz-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/apimesh-xyz/authentication/apimesh-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apimesh-xyz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/apimesh-xyz/security/apimesh-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apimesh-xyz-domain-security.yml
- group: design
  href: https://artifacts.apis.io/apimesh-xyz/conventions/apimesh-xyz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apimesh-xyz-conventions.yml
- group: other
  href: https://artifacts.apis.io/apimesh-xyz/regulatory/apimesh-xyz-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/apimesh-xyz-regulatory-posture.yml
- group: operate
  href: https://artifacts.apis.io/apimesh-xyz/changelog/apimesh-xyz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/apimesh-xyz-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/apimesh-xyz/plans/apimesh-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apimesh-xyz-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apimesh-xyz/rate-limits/apimesh-xyz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apimesh-xyz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apimesh-xyz/terms/apimesh-xyz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apimesh-xyz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apimesh-xyz/privacy/apimesh-xyz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apimesh-xyz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apimesh-xyz/eligibility/apimesh-xyz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apimesh-xyz-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/apimesh-xyz/data-license/apimesh-xyz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apimesh-xyz-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://apimesh.xyz/.well-known/agent-skills/index.json
created: '2026-09-19'
description: 'APIMesh (apimesh.xyz) is a solo, MIT-licensed developer-tools project by Maximus Beato that launched in February 2026 as a pay-per-call web-analysis API marketplace — SEO audits, security headers, email verification, tech-stack detection and dozens of autonomously generated endpoints, each on its own subdomain and payable by x402 (USDC on Base), Stripe Machine Payments Protocol or prepaid API-key credits, with a 76-tool MCP server on npm. The marketplace was retired on 2026-05-11 and the domain now hosts two free "wedge" tools: agentsmd (normalize AGENTS.md, CLAUDE.md and other agent rules files via POST /normalize, a CLI and an MCP server) and stripesig (a webhook signature debugger for Stripe, GitHub, Slack and Shopify via POST /check). The A2A agent card, ai-plugin manifest, OpenAPI, llms.txt and x402/MPP discovery documents are still served and describe the retired surface.'
finops:
- has_sources: true
  method: derived
  name: APIMesh Finops
  primary_unit: ''
  service_category: ''
  slug: apimesh-xyz-finops
  template: true
image: https://apimesh.xyz/logo.svg
layout: provider
mcp_servers:
- description: APIMesh ships two first-party MCP servers, both distributed as npm packages that run locally over stdio. @mbeato/apimesh-mcp-server (v1.8.2, 2026-04-26) registers 76 tools that call the pay-per-call m
  name: APIMesh MCP Server
  slug: apimesh-xyz-mcp-yml
modified: '2026-09-19'
name: APIMesh
nav: Providers
network: true
overview: 'APIMesh publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including API Mesh API, Health API, Preview API, and 3 more. Tagged areas include Web Analysis, SEO, Web Security, Email Verification, and Developer Tools.


  The APIMesh catalog on APIs.io includes 1 Spectral governance ruleset.


  APIMesh''s developer surface includes documentation, API reference, getting-started guide, support, GitHub presence, pricing, signup flow, and 40 more developer resources.'
plans:
- name: APIMesh Plans Pricing
  plan_count: 2
  slug: apimesh-xyz-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 4
  name: APIMesh Rate Limits
  slug: apimesh-xyz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: APIMesh API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: apimesh-xyz-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 15.1
      score: 25.0
      weight: 0.15
    - against: base
      contribution: -5.71
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 57.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.9
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 20.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 48.9
    developer_ergonomics: 73.7
    discoverability: 63.3
    operational_transparency: 52.4
  open_source:
    applies: true
    score: 0.0
  previous_composite: 52.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/apimesh-xyz/apimesh-xyz-2026-10-11T095927.png
security:
- kind: authentication
  name: APIMesh Authentication
  slug: apimesh-xyz-authentication
  summary_line: apiKey/x402/mpp/none · 4 schemes
- kind: domain-security
  name: APIMesh Domain Security
  slug: apimesh-xyz-domain-security
  summary_line: TLSv1.3 · HSTS
slug: apimesh-xyz
tags:
- Web Analysis
- SEO
- Web Security
- Email Verification
- Developer Tools
- Micropayments
- x402
- MCP
- Agent-Native
- Webhook
- AI Coding Agents
- Open Source
- A2A
website: https://apimesh.xyz/
---
