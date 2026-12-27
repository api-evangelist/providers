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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 43.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ManHourPlan Agentic Access
  operation_count: 17
  slug: manhourplan-com-agentic-access
  summary_line: 17 operations · 1 acting
api_count: 3
apis:
- description: Remote Streamable HTTP MCP server for single and bulk email verification (syntax, disposable, MX, deliverability score) and domain intelligence, billed in credits from a free self-serve key.
  name: VerifAI MCP Server
  slug: verifai
- description: Remote Streamable HTTP MCP server for website health audits covering SEO, performance, SSL, security headers, mobile readiness and broken links, billed in credits from a free self-serve key.
  name: SiteDoctor MCP Server
  slug: sitedoctor
- description: Remote Streamable HTTP MCP server for Solana token rug-pull risk scans (mint and freeze authority, holder concentration, liquidity) and trending-token discovery, billed in credits from a free self-ser
  name: RugShield MCP Server
  slug: rugshield
- description: Free check of how readable a website is for AI agents (llms.txt, robots.txt AI-crawler rules, sitemap, schema.org, MCP and x402 discovery, api-catalog, OpenAPI, no-JS rendering) returning a 0-100 scor
  name: Agent-Ready Scan API
  slug: agent-ready-scan
- description: Agent2Agent (v0.3.0) JSON-RPC agent that reads a URL and returns Markdown, links, domain intelligence, security headers or a prompt-injection check, using the shared free trial and then pointing to th
  name: PageMD A2A Agent
  slug: pagemd-a2a
- baseURL: https://wallet-doctor-x402.m-zikriz.workers.dev
  baseurl_source: declared
  description: The Approvals API from ManHourPlan, for approvals.
  name: ManHourPlan Approvals API
  slug: manhourplan-com-approvals-api
- baseURL: https://wallet-doctor-x402.m-zikriz.workers.dev
  baseurl_source: declared
  description: The Balance API from ManHourPlan, for balance.
  name: ManHourPlan Balance API
  slug: manhourplan-com-balance-api
- baseURL: https://manhourplan.com/credits
  baseurl_source: declared
  description: The Checkout API from ManHourPlan, for checkout.
  name: ManHourPlan Checkout API
  slug: manhourplan-com-checkout-api
- baseURL: https://pagemd-x402.m-zikriz.workers.dev
  baseurl_source: declared
  description: The Company Enrich API from ManHourPlan, for company enrich.
  name: ManHourPlan Company Enrich API
  slug: manhourplan-com-company-enrich-api
- baseURL: https://pagemd-x402.m-zikriz.workers.dev
  baseurl_source: declared
  description: The Domain API from ManHourPlan, for domain.
  name: ManHourPlan Domain API
  slug: manhourplan-com-domain-api
- baseURL: https://wallet-doctor-x402.m-zikriz.workers.dev
  baseurl_source: declared
  description: The Drain Forensics API from ManHourPlan, for drain forensics.
  name: ManHourPlan Drain Forensics API
  slug: manhourplan-com-drain-forensics-api
- baseURL: https://pagemd-x402.m-zikriz.workers.dev
  baseurl_source: declared
  description: The Headers API from ManHourPlan, for headers.
  name: ManHourPlan Headers API
  slug: manhourplan-com-headers-api
- baseURL: https://pagemd-x402.m-zikriz.workers.dev
  baseurl_source: declared
  description: The Injection API from ManHourPlan, for injection.
  name: ManHourPlan Injection API
  slug: manhourplan-com-injection-api
- baseURL: https://pagemd-x402.m-zikriz.workers.dev
  baseurl_source: declared
  description: The Links API from ManHourPlan, for links.
  name: ManHourPlan Links API
  slug: manhourplan-com-links-api
- baseURL: https://pagemd-x402.m-zikriz.workers.dev
  baseurl_source: declared
  description: The Read API from ManHourPlan, for read.
  name: ManHourPlan Read API
  slug: manhourplan-com-read-api
- baseURL: https://pagemd-x402.m-zikriz.workers.dev
  baseurl_source: declared
  description: The Site Audit API from ManHourPlan, for site audit.
  name: ManHourPlan Site Audit API
  slug: manhourplan-com-site-audit-api
- baseURL: https://pagemd-x402.m-zikriz.workers.dev
  baseurl_source: declared
  description: The Sitedoctor Audit API from ManHourPlan, for sitedoctor audit.
  name: ManHourPlan Sitedoctor Audit API
  slug: manhourplan-com-sitedoctor-audit-api
- baseURL: https://manhourplan.com/credits
  baseurl_source: declared
  description: The Status API from ManHourPlan, for status.
  name: ManHourPlan Status API
  slug: manhourplan-com-status-api
- baseURL: https://wallet-doctor-x402.m-zikriz.workers.dev
  baseurl_source: declared
  description: The Token Safety API from ManHourPlan, for token safety.
  name: ManHourPlan Token Safety API
  slug: manhourplan-com-token-safety-api
- baseURL: https://wallet-doctor-x402.m-zikriz.workers.dev
  baseurl_source: declared
  description: The Txtrace API from ManHourPlan, for txtrace.
  name: ManHourPlan Txtrace API
  slug: manhourplan-com-txtrace-api
- baseURL: https://pagemd-x402.m-zikriz.workers.dev
  baseurl_source: declared
  description: The Verify Email API from ManHourPlan, for verify email.
  name: ManHourPlan Verify Email API
  slug: manhourplan-com-verify-email-api
artifact_total: 38
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://pagemd-x402.m-zikriz.workers.dev/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://manhourplan.com/wallet-doctor/mcp
- group: agent
  href: https://artifacts.apis.io/manhourplan-com/agentic-access/manhourplan-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/manhourplan-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/manhourplan-com/rate-limits/manhourplan-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/manhourplan-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/manhourplan-com/plans/manhourplan-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/manhourplan-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/manhourplan-com/rules/manhourplan-com-rules.yml
  title: ''
  type: Spectral
  url: rules/manhourplan-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/manhourplan-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/manhourplan-com/conventions/manhourplan-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/manhourplan-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/manhourplan-com/authentication/manhourplan-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/manhourplan-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/manhourplan-com/errors/manhourplan-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/manhourplan-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/manhourplan-com/conformance/manhourplan-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/manhourplan-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/manhourplan-com/llms/manhourplan-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/manhourplan-com-llms.txt
- group: other
  href: https://artifacts.apis.io/manhourplan-com/a2a/manhourplan-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/manhourplan-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/manhourplan-com/mcp/manhourplan-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/manhourplan-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/manhourplan-com/well-known/manhourplan-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/manhourplan-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/manhourplan-com/hosts/manhourplan-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/manhourplan-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/manhourplan-com/integrations/manhourplan-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/manhourplan-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/manhourplan-com/packages/manhourplan-com-packages.yml
  title: ''
  type: SDKs
  url: packages/manhourplan-com-packages.yml
- group: build
  href: https://artifacts.apis.io/manhourplan-com/packages/manhourplan-com-packages.yml
  title: ''
  type: Packages
  url: packages/manhourplan-com-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://manhourplan.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/manhourplan-com/security/manhourplan-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manhourplan-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://manhourplan.com/
- group: docs
  title: ''
  type: Documentation
  url: https://manhourplan.com/tools/
- group: start
  title: ''
  type: GettingStarted
  url: https://manhourplan.com/llms-install.md
- group: company
  title: ''
  type: Blog
  url: https://manhourplan.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://manhourplan.com/#pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://manhourplan.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://manhourplan.com/about/#terms
- group: operate
  title: ''
  type: Support
  url: https://manhourplan.com/contact/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://manhourplan.com/privacy/
created: '2026-12-23'
description: 'ManHourPlan is a small independent project that publishes a browser-based Part-145 man-hour planning calculator for helicopter maintenance organisations (EASA AMC1 145.A.30(d), IOGP-690 offshore manning) and a set of pay-per-use tools for AI agents: the VerifAI, SiteDoctor and RugShield remote MCP servers, the Wallet Doctor and PageMD x402 pay-per-call HTTP APIs (USDC on Base or Solana), a PageMD A2A agent, and the free Agent-Ready Scan website readiness check. This profile was harvested from the A2A registry under the Agent-Ready Scan name.'
image: https://manhourplan.com/og/manhourplan.png
layout: provider
mcp_servers:
- description: ''
  name: ManHourPlan MCP Server
  slug: mcp
- description: ''
  name: ManHourPlan MCP Server
  slug: mcp-2
- description: ''
  name: ManHourPlan MCP Server
  slug: mcp-3
- description: ''
  name: ManHourPlan MCP Server
  slug: mcp-4
- description: ''
  name: ManHourPlan MCP Server
  slug: mcp-5
modified: '2026-12-23'
name: ManHourPlan
nav: Providers
network: true
overview: 'ManHourPlan publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Approvals API, Balance API, Checkout API, and 18 more. Tagged areas include Helicopter MRO, Man-Hour Planning, MCP, x402, and AI Agents.


  The ManHourPlan catalog on APIs.io includes 1 Spectral governance ruleset.


  ManHourPlan''s developer surface includes authentication, API reference, documentation, getting-started guide, engineering blog, pricing, support, and 23 more developer resources.'
plans:
- name: ManHourPlan Plans Pricing
  plan_count: 4
  slug: manhourplan-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: ManHourPlan Rate Limits
  slug: manhourplan-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: ManHourPlan API Rules
  rule_count: 43
  severity_counts:
    error: 34
    hint: 0
    info: 5
    warn: 4
  slug: manhourplan-com-rules
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.72
  coverage:
    artifact_dirs: 22
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 60.0
    developer_ergonomics: 55.2
    discoverability: 80.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ManHourPlan Authentication
  slug: manhourplan-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ManHourPlan Domain Security
  slug: manhourplan-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: agent-ready-scan
  slug: manhourplan-com-agent-ready-scan
  url: https://artifacts.apis.io/manhourplan-com/skills/manhourplan-com-agent-ready-scan.md
- name: pagemd
  slug: manhourplan-com-pagemd
  url: https://artifacts.apis.io/manhourplan-com/skills/manhourplan-com-pagemd.md
- name: rugshield
  slug: manhourplan-com-rugshield
  url: https://artifacts.apis.io/manhourplan-com/skills/manhourplan-com-rugshield.md
- name: sitedoctor
  slug: manhourplan-com-sitedoctor
  url: https://artifacts.apis.io/manhourplan-com/skills/manhourplan-com-sitedoctor.md
- name: verifai
  slug: manhourplan-com-verifai
  url: https://artifacts.apis.io/manhourplan-com/skills/manhourplan-com-verifai.md
- name: wallet-doctor
  slug: manhourplan-com-wallet-doctor
  url: https://artifacts.apis.io/manhourplan-com/skills/manhourplan-com-wallet-doctor.md
slug: manhourplan-com
tags:
- Helicopter MRO
- Man-Hour Planning
- MCP
- x402
- AI Agents
- Web Scraping
- Email Verification
- Solana
- Website Audit
website: https://manhourplan.com/
---
