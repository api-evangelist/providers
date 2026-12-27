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
    agent_card: near-conformant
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 39.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 1
  name: ShipBastion Agentic Access
  operation_count: 188
  slug: shipbastion-com-agentic-access
  summary_line: 188 operations · 62 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: 'Free, unauthenticated remote MCP server (Streamable HTTP) exposing read-only launch-audit tools: brand and trademark availability, email deliverability, AI search visibility, web-app security and a co'
  name: ShipBastion MCP Server
  slug: shipbastion-mcp-server
- baseURL: https://shipbastion.com
  baseurl_source: declared
  description: The AI Agents API from ShipBastion, for ai agents.
  name: ShipBastion AI Agents API
  slug: shipbastion-com-ai-agents-api
- baseURL: https://shipbastion.com
  baseurl_source: declared
  description: The AI API from ShipBastion, for ai.
  name: ShipBastion AI API
  slug: shipbastion-com-ai-api
- baseURL: https://shipbastion.com
  baseurl_source: declared
  description: The Data API from ShipBastion, for data.
  name: ShipBastion Data API
  slug: shipbastion-com-data-api
- baseURL: https://shipbastion.com
  baseurl_source: declared
  description: The DeFi API from ShipBastion, for defi.
  name: ShipBastion De Fi API
  slug: shipbastion-com-defi-api
- baseURL: https://shipbastion.com
  baseurl_source: declared
  description: The Finance API from ShipBastion, for finance.
  name: ShipBastion Finance API
  slug: shipbastion-com-finance-api
- baseURL: https://shipbastion.com
  baseurl_source: declared
  description: The Health API from ShipBastion, for health.
  name: ShipBastion Health API
  slug: shipbastion-com-health-api
- baseURL: https://shipbastion.com
  baseurl_source: declared
  description: The Intelligence API from ShipBastion, for intelligence.
  name: ShipBastion Intelligence API
  slug: shipbastion-com-intelligence-api
- baseURL: https://shipbastion.com
  baseurl_source: declared
  description: The PredictionMarkets API from ShipBastion, for predictionmarkets.
  name: ShipBastion Prediction Markets API
  slug: shipbastion-com-predictionmarkets-api
- baseURL: https://shipbastion.com
  baseurl_source: declared
  description: The Samples API from ShipBastion, for samples.
  name: ShipBastion Samples API
  slug: shipbastion-com-samples-api
- baseURL: https://shipbastion.com
  baseurl_source: declared
  description: The Security API from ShipBastion, for security.
  name: ShipBastion Security API
  slug: shipbastion-com-security-api
- baseURL: https://shipbastion.com
  baseurl_source: declared
  description: The Tools API from ShipBastion, for tools.
  name: ShipBastion Tools API
  slug: shipbastion-com-tools-api
- baseURL: https://shipbastion.com
  baseurl_source: declared
  description: The Verification API from ShipBastion, for verification.
  name: ShipBastion Verification API
  slug: shipbastion-com-verification-api
- baseURL: https://shipbastion.com
  baseurl_source: declared
  description: The Web API from ShipBastion, for web.
  name: ShipBastion Web API
  slug: shipbastion-com-web-api
- baseURL: https://shipbastion.com
  baseurl_source: declared
  description: The .well Known API from ShipBastion, for .well known.
  name: ShipBastion .well Known API
  slug: shipbastion-com-well-known-api
artifact_total: 26
common:
- group: auth
  title: ''
  type: TrustCenter
  url: https://shipbastion.com/trust/fly.io
- group: start
  title: ''
  type: GettingStarted
  url: https://shipbastion.com/guides/bimi-vmc-certificate-setup
- group: build
  href: https://artifacts.apis.io/shipbastion-com/integrations/shipbastion-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/shipbastion-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/shipbastion-com/agentic-access/shipbastion-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shipbastion-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/shipbastion-com/rate-limits/shipbastion-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shipbastion-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shipbastion-com/plans/shipbastion-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shipbastion-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shipbastion-com/rules/shipbastion-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shipbastion-com-rules.yml
- group: design
  href: https://artifacts.apis.io/shipbastion-com/vocabulary/shipbastion-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shipbastion-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shipbastion-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shipbastion-com/conventions/shipbastion-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shipbastion-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/shipbastion-com/sandbox/shipbastion-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/shipbastion-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/shipbastion-com/errors/shipbastion-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shipbastion-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shipbastion-com/conformance/shipbastion-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shipbastion-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shipbastion-com/llms/shipbastion-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shipbastion-com-llms.txt
- group: other
  href: https://artifacts.apis.io/shipbastion-com/a2a/shipbastion-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/shipbastion-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/shipbastion-com/mcp/shipbastion-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/shipbastion-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/shipbastion-com/mcp/shipbastion-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shipbastion-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/shipbastion-com/well-known/shipbastion-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shipbastion-com-security.txt
- group: auth
  href: https://artifacts.apis.io/shipbastion-com/well-known/shipbastion-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shipbastion-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/shipbastion-com/well-known/shipbastion-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shipbastion-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shipbastion-com/hosts/shipbastion-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shipbastion-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/shipbastion-com/packages/shipbastion-com-packages.yml
  title: ''
  type: SDKs
  url: packages/shipbastion-com-packages.yml
- group: build
  href: https://artifacts.apis.io/shipbastion-com/packages/shipbastion-com-packages.yml
  title: ''
  type: Packages
  url: packages/shipbastion-com-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://shipbastion.com/security
- group: auth
  href: https://artifacts.apis.io/shipbastion-com/authentication/shipbastion-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shipbastion-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shipbastion-com/security/shipbastion-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shipbastion-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shipbastion-com/security/shipbastion-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipbastion-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shipbastion.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shipbastion.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://shipbastion.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shipbastion
- group: start
  title: ''
  type: Login
  url: https://shipbastion.com/?auth=signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shipbastion.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shipbastion.com/terms
- group: operate
  title: ''
  type: Support
  url: https://shipbastion.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://shipbastion.com/#pricing
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://shipbastion.com/privacy
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ShipBastion
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ShipBastion
created: '2026-12-23'
description: ShipBastion is a read-only pre-launch audit platform for indie SaaS, agencies and AI-built web apps. One scan checks web security and leaked client-side secrets (VibeShield), AI search / GEO readiness and llms.txt (CiteReady), SPF/DKIM/DMARC email authentication (InboxShield) and brand, domain and handle availability (BrandShield). It offers free public REST endpoints, a free remote MCP server, a GitHub Action CI gate, Pro workspace tokens, and per-call x402/MPP metered intelligence endpoints paid in USDC. Its sister product CartVerdict audits Google Merchant Center compliance for e-commerce stores.
image: https://shipbastion.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.shipbastion.com over streamable HTTP; 5 tools listed.
  name: ShipBastion MCP server (mcp-launch-audit)
  slug: shipbastion-mcp-server-mcp-launch-audit
modified: '2026-12-23'
name: ShipBastion
nav: Providers
network: true
overview: 'ShipBastion publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including AI Agents API, AI API, Data API, and 12 more. Tagged areas include Company, Security, Email Deliverability, DMARC, and AI Search.


  The ShipBastion catalog on APIs.io includes 1 Spectral governance ruleset.


  ShipBastion''s developer surface includes getting-started guide, sandbox, authentication, documentation, API reference, support, pricing, and 32 more developer resources.'
plans:
- name: ShipBastion Plans Pricing
  plan_count: 3
  slug: shipbastion-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: ShipBastion Rate Limits
  slug: shipbastion-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: ShipBastion API Rules
  rule_count: 46
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 5
  slug: shipbastion-com-rules
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.79
      facet: regulatory
      mean: 15.1
      score: 40.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.36
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 65.2
    developer_ergonomics: 64.4
    discoverability: 85.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ShipBastion Authentication
  slug: shipbastion-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ShipBastion Domain Security
  slug: shipbastion-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ShipBastion Vulnerability Disclosure
  slug: shipbastion-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: shipbastion-email-and-ai-search-audit
  slug: shipbastion-com-email-and-ai-search-audit
  url: https://artifacts.apis.io/shipbastion-com/skills/shipbastion-com-email-and-ai-search-audit.md
- name: shipbastion-pre-launch-security-audit
  slug: shipbastion-com-pre-launch-security-audit
  url: https://artifacts.apis.io/shipbastion-com/skills/shipbastion-com-pre-launch-security-audit.md
- name: shipbastion-launch-audit
  slug: shipbastion-com-provider-skill
  url: https://artifacts.apis.io/shipbastion-com/skills/shipbastion-com-provider-skill.md
slug: shipbastion-com
tags:
- Company
- Security
- Email Deliverability
- DMARC
- AI Search
- Geo
- MCP
- x402
- Website Auditing
- Developer Tools
website: https://shipbastion.com/
---
