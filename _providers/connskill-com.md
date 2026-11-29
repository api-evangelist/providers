---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    agent_skills: true
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 61
  human_in_the_loop: 0
  name: CONNSKILL Agentic Access
  operation_count: 88
  slug: connskill-com-agentic-access
  summary_line: 88 operations · 61 acting
api_count: 2
apis:
- description: 'Model Context Protocol surface for the same catalogue: a hosted Streamable-HTTP endpoint at agent.connskill.com/mcp (protocol 2025-06-18, serverInfo connskill-growth-services 0.2.1, POST-only, 78 tool'
  name: CONNSKILL Growth Services MCP Server
  slug: connskill-growth-services-mcp-server
- description: A2A merchant agent (protocolVersion 0.3.0, JSON-RPC at agent.connskill.com/a2a) whose card at /.well-known/agent-card.json (also served at the legacy /.well-known/agent.json) lists 47 skills mirroring
  name: CONNSKILL Growth Services A2A Agent
  slug: connskill-growth-services-a2a-agent
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The Analytics API from CONNSKILL — 3 operation(s) for analytics.
  name: CONNSKILL Analytics API
  slug: connskill-com-analytics-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The Conformance API from CONNSKILL — 1 operation(s) for conformance.
  name: CONNSKILL Conformance API
  slug: connskill-com-conformance-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The Directory API from CONNSKILL — 4 operation(s) for directory.
  name: CONNSKILL Directory API
  slug: connskill-com-directory-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The Discovery API from CONNSKILL — 2 operation(s) for discovery.
  name: CONNSKILL Discovery API
  slug: connskill-com-discovery-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The EU-LLM API from CONNSKILL — 3 operation(s) for eu-llm.
  name: CONNSKILL EU LLM API
  slug: connskill-com-eu-llm-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The Health API from CONNSKILL — 1 operation(s) for health.
  name: CONNSKILL Health API
  slug: connskill-com-health-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The Mail API from CONNSKILL — 2 operation(s) for mail.
  name: CONNSKILL Mail API
  slug: connskill-com-mail-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The Meta API from CONNSKILL — 8 operation(s) for meta.
  name: CONNSKILL Meta API
  slug: connskill-com-meta-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The Payments API from CONNSKILL — 1 operation(s) for payments.
  name: CONNSKILL Payments API
  slug: connskill-com-payments-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The SEO API from CONNSKILL — 29 operation(s) for seo.
  name: CONNSKILL SEO API
  slug: connskill-com-seo-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The SERP API from CONNSKILL — 4 operation(s) for serp.
  name: CONNSKILL SERP API
  slug: connskill-com-serp-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The SMM API from CONNSKILL — 8 operation(s) for smm.
  name: CONNSKILL SMM API
  slug: connskill-com-smm-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The SMS API from CONNSKILL — 9 operation(s) for sms.
  name: CONNSKILL SMS API
  slug: connskill-com-sms-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The Status.json API from CONNSKILL — 1 operation(s) for status.json.
  name: CONNSKILL Status.json API
  slug: connskill-com-status-json-api
- baseURL: https://agent.connskill.com
  baseurl_source: declared
  description: The Support API from CONNSKILL — 6 operation(s) for support.
  name: CONNSKILL Support API
  slug: connskill-com-support-api
- baseURL: https://agent.connskill.com/mcp
  baseurl_source: declared
  description: The On Chain API from CONNSKILL — 3 operation(s) for on chain.
  name: CONNSKILL On Chain API
  slug: connskill-com-on-chain-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/connskill-com/capabilities/connskill-com-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/connskill-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/connskill-com/agentic-access/connskill-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/connskill-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/connskill-com/security/connskill-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/connskill-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://connskill.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agent.connskill.com/
- group: docs
  title: ''
  type: Documentation
  url: https://agent.connskill.com/
- group: docs
  title: ''
  type: APIReference
  url: https://agent.connskill.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://agent.connskill.com/prompts
- group: operate
  title: ''
  type: Support
  url: https://agent.connskill.com/support
- group: company
  title: ''
  type: Blog
  url: https://agent.connskill.com/news
- group: company
  title: ''
  type: Newsroom
  url: https://connskill.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CONN-SKILL
- group: commercial
  title: ''
  type: Pricing
  url: https://agent.connskill.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://connskill.com/agb/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agent.connskill.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://agent.connskill.com/status
- group: operate
  href: https://artifacts.apis.io/connskill-com/changelog/connskill-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/connskill-com-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://agent.connskill.com/news
- group: design
  href: https://artifacts.apis.io/connskill-com/lifecycle/connskill-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/connskill-com-lifecycle.yml
- group: docs
  href: https://artifacts.apis.io/connskill-com/openapi/connskill-com-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/connskill-com-openapi.yml
- group: other
  href: https://artifacts.apis.io/connskill-com/overlays/connskill-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/connskill-com-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/connskill-com/authentication/connskill-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/connskill-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/connskill-com/conventions/connskill-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/connskill-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/connskill-com/conventions/connskill-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/connskill-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/connskill-com/errors/connskill-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/connskill-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/connskill-com/conformance/connskill-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/connskill-com-conformance.yml
- group: operate
  href: https://artifacts.apis.io/connskill-com/rate-limits/connskill-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/connskill-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/connskill-com/plans/connskill-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/connskill-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/connskill-com/data-model/connskill-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/connskill-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/connskill-com/packages/connskill-com-packages.yml
  title: ''
  type: Packages
  url: packages/connskill-com-packages.yml
- group: build
  href: https://artifacts.apis.io/connskill-com/packages/connskill-com-packages.yml
  title: ''
  type: SDKs
  url: packages/connskill-com-packages.yml
- group: build
  href: https://artifacts.apis.io/connskill-com/cli/connskill-com-cli.yml
  title: ''
  type: CLI
  url: cli/connskill-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/connskill-com/mcp/connskill-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/connskill-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/connskill-com/mcp/connskill-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/connskill-com-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/connskill-com/a2a/connskill-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/connskill-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/connskill-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/connskill-com/llms/connskill-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/connskill-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/connskill-com/well-known/connskill-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/connskill-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/connskill-com/regulatory/connskill-com-regulatory-posture.yml
  title: ''
  type: DataResidency
  url: regulatory/connskill-com-regulatory-posture.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://agent.connskill.com/privacy
- group: other
  href: https://artifacts.apis.io/connskill-com/regulatory/connskill-com-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/connskill-com-regulatory-posture.yml
- group: commercial
  href: https://artifacts.apis.io/connskill-com/terms/connskill-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/connskill-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/connskill-com/privacy/connskill-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/connskill-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/connskill-com/eligibility/connskill-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/connskill-com-eligibility.yml
created: '2026-09-19'
description: CONNSKILL GmbH & Co. KG is a web design, branding and marketing agency in Traunstein, Germany (HRA 14164, Amtsgericht Traunstein) that also builds and operates CONNSKILL Growth Services at agent.connskill.com — a pay-per-call marketplace for AI agents. It sells Google SERP and keyword research data, site audits, backlinks and competitor intelligence, SMS verification numbers and US number rentals, receive-only e-mail inboxes, social marketing orders, OpenAI-compatible LLM chat and embeddings hosted in Germany, x402 seller trust checks, leak exposure and domain security grades, read-only EVM chain data and cookieless website analytics, plus a free marketplace layer (wishlist, job board, curated x402 directory, published conformance reports). Every call is priced individually and paid in USDC on Base via x402 with no account or API key. The surface is published as OpenAPI 3.1, an A2A agent card, a hosted MCP endpoint and an npm MCP server, llms.txt, ai-plugin.json and an x402
  discovery document.
finops:
- has_sources: true
  method: derived
  name: CONNSKILL Finops
  primary_unit: call
  service_category: ''
  slug: connskill-com-finops
  template: false
image: https://agent.connskill.com/icon.png
layout: provider
mcp_servers:
- description: 'CONNSKILL ships the same tool surface two ways: a hosted Streamable-HTTP MCP endpoint at https://agent.connskill.com/mcp (POST-only JSON-RPC; a GET answers 405 {"error":"streamable_http_post_only"}; s'
  name: MCP manifest (hosted Streamable HTTP + npm stdio; live tools/list captured)
  slug: connskill-growth-services
modified: '2026-09-19'
name: CONNSKILL
nav: Providers
network: true
overview: 'CONNSKILL publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Analytics API, Conformance API, Directory API, and 15 more. Tagged areas include Company, SEO, SERP, Keyword Research, and x402.


  The CONNSKILL catalog on APIs.io includes 1 Spectral governance ruleset.


  CONNSKILL''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, changelog, and 37 more developer resources.'
plans:
- name: CONNSKILL Plans Pricing
  plan_count: 17
  slug: connskill-com-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: CONNSKILL Rate Limits
  slug: connskill-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: CONNSKILL API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 6
  slug: connskill-com-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 19.5
      score: 22.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.46
  coverage:
    artifact_dirs: 38
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 52.3
    developer_ergonomics: 78.6
    discoverability: 76.7
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/connskill-com/connskill-com-2026-10-11T103216.png
security:
- kind: authentication
  name: CONNSKILL Authentication
  slug: connskill-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: CONNSKILL Domain Security
  slug: connskill-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: connskill-growth
  slug: connskill-com-connskill-growth
- name: Rent an SMS verification number and read the code
  slug: connskill-com-sms-verification
- name: Vet an x402 seller before paying it
  slug: connskill-com-vet-x402-seller
slug: connskill-com
tags:
- Company
- SEO
- SERP
- Keyword Research
- x402
- Agentic Payments
- AI Agents
- MCP
- A2A
- SMS Verification
- Inference
- Social Media Marketing
- Web Analytics
- Blockchain Data
- Marketing Agency
- Germany
website: https://connskill.com/
---
