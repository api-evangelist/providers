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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Free3D.io Agentic Access
  operation_count: 6
  slug: free3d-io-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server exposing catalog search and public model cards for free, and x402-gated model downloads.
  name: Free3D.io MCP Server
  slug: free3d-io-mcp
- baseURL: https://free3d.io
  baseurl_source: declared
  description: The Model API from Free3D.io, for model.
  name: Free3D.io Model API
  slug: free3d-io-model-api
- baseURL: https://free3d.io
  baseurl_source: declared
  description: The X402 API from Free3D.io, for x402.
  name: Free3D.io X402 API
  slug: free3d-io-x402-api
artifact_total: 11
common:
- group: operate
  title: ''
  type: Support
  url: https://free3d.io/tag/support
- group: start
  title: ''
  type: Sandbox
  url: https://free3d.io/tag/console
- group: company
  title: ''
  type: Newsroom
  url: https://free3d.io/tag/press
- group: agent
  href: https://artifacts.apis.io/free3d-io/agentic-access/free3d-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/free3d-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/free3d-io/rate-limits/free3d-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/free3d-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/free3d-io/plans/free3d-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/free3d-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/free3d-io/rules/free3d-io-rules.yml
  title: ''
  type: Spectral
  url: rules/free3d-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/free3d-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/free3d-io/conventions/free3d-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/free3d-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/free3d-io/errors/free3d-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/free3d-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/free3d-io/errors/free3d-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/free3d-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/free3d-io/conformance/free3d-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/free3d-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/free3d-io/llms/free3d-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/free3d-io-llms.txt
- group: other
  href: https://artifacts.apis.io/free3d-io/a2a/free3d-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/free3d-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/free3d-io/well-known/free3d-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/free3d-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/free3d-io/hosts/free3d-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/free3d-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/free3d-io/vendors/free3d-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/free3d-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/free3d-io/authentication/free3d-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/free3d-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/free3d-io/security/free3d-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/free3d-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://free3d.io/
- group: docs
  title: ''
  type: Documentation
  url: https://free3d.io/x402/docs.html
- group: commercial
  title: ''
  type: Pricing
  url: https://free3d.io/x402/docs.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://free3d.io/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://free3d.io/privacy.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://free3d.io/privacy.html
- group: other
  title: ''
  type: APICatalog
  url: https://free3d.io/.well-known/api-catalog
created: '2026-12-25'
description: Free3D.io (free3D.io) is a free archive of interior, architectural and game 3D models in formats such as .gsm, .obj and .3ds for ArchiCAD, Enscape, Twinmotion and similar tools. Human browsing is free; automated AI-agent access is paid through the open x402 payment protocol (USDC, USDT or PYUSD on Base, Arbitrum, Solana or TRON) or monthly X-API-Key subscriptions. It publishes an OpenAPI description of its x402 machine interface, a remote MCP server for catalog search, model cards and paid downloads, an A2A agent card, an llms.txt policy and a packaged agent payment skill.
image: https://free3d.io/android-chrome-512x512.png
layout: provider
mcp_servers:
- description: Remote MCP server at free3d.io; 3 tools listed.
  name: free3d.io MCP server
  slug: free3d-io-mcp-server
modified: '2026-12-25'
name: Free3D.io
nav: Providers
network: true
overview: 'Free3D.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Model API, X402 API, and 1 more. Tagged areas include Company, 3D Models, Digital Assets, x402, and Agentic Payments.


  The Free3D.io catalog on APIs.io includes 1 Spectral governance ruleset.


  Free3D.io''s developer surface includes support, sandbox, authentication, documentation, pricing, and 21 more developer resources.'
plans:
- name: Free3D.io Plans Pricing
  plan_count: 4
  slug: free3d-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: Free3D.io Rate Limits
  slug: free3d-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Free3D.io API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: free3d-io-rules
score:
  band: developing
  composite: 47.5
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
    base: 47.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.54
  coverage:
    artifact_dirs: 20
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 60.4
    developer_ergonomics: 39.5
    discoverability: 86.7
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Free3D.io Authentication
  slug: free3d-io-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Free3D.io Domain Security
  slug: free3d-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: free3d-x402-payment
  slug: free3d-io-x402-payment
  url: https://artifacts.apis.io/free3d-io/skills/free3d-io-x402-payment.md
slug: free3d-io
tags:
- Company
- 3D Models
- Digital Assets
- x402
- Agentic Payments
- MCP
- Architecture
- Stablecoins
website: https://free3d.io/
---
