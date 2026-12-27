---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 13.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: No‑KYC crypto VPS API providing sandboxed compute and VPS management.
  name: EQVPS API
  slug: eqvps-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/eqvps-com/plans/eqvps-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eqvps-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://eqvps.com/.well-known/disclosure-policy.txt
- group: auth
  href: https://artifacts.apis.io/eqvps-com/authentication/eqvps-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eqvps-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/eqvps-com/conformance/eqvps-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eqvps-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eqvps-com/llms/eqvps-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eqvps-com-llms.txt
- group: other
  href: https://artifacts.apis.io/eqvps-com/a2a/eqvps-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/eqvps-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/eqvps-com/mcp/eqvps-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eqvps-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/eqvps-com/well-known/eqvps-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eqvps-com-security.txt
- group: agent
  href: https://artifacts.apis.io/eqvps-com/well-known/eqvps-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eqvps-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/eqvps-com/hosts/eqvps-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eqvps-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/eqvps-com/vendors/eqvps-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eqvps-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eqvps.com/en/terms
- group: operate
  title: ''
  type: Support
  url: https://eqvps.com/en/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eqvps.com/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://eqvps.com/en/docs/plans
- group: docs
  title: ''
  type: Documentation
  url: https://eqvps.com/en/docs
- group: company
  title: ''
  type: Blog
  url: https://eqvps.com/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://eqvps.com/en/use-cases/host-openclaw-on-a-vps
- group: docs
  title: ''
  type: APIReference
  url: https://eqvps.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/eqvps-com/security/eqvps-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eqvps-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eqvps-com/security/eqvps-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eqvps-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eqvps.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://eqvps.com/.well-known/agent-skills/index.json
created: '2026-11-07'
description: EQVPS provides private, no‑KYC cryptocurrency‑focused virtual private servers hosted in the EU. It offers per‑second code sandboxes for AI agents, email‑only signup, and payment via USDC, USDT, BTC or XMR. Plans start from $3 per month, targeting privacy‑conscious users and developers needing secure, anonymous compute resources.
image: https://eqvps.com/en/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.eqvps.com.
  name: EQVPS MCP Server
  slug: eqvps-com-mcp-yml
modified: '2026-11-07'
name: EQVPS
nav: Providers
network: true
overview: 'EQVPS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Private, VPS, Cryptocurrency, NoKYC, and EU.


  EQVPS''s developer surface includes authentication, support, pricing, documentation, engineering blog, getting-started guide, API reference, and 16 more developer resources.'
plans:
- name: EQVPS Plans Pricing
  plan_count: 16
  slug: eqvps-com-plans-pricing
random_paper: 3
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 31.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.76
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 52.8
    discoverability: 85.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.8
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EQVPS Authentication
  slug: eqvps-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EQVPS Domain Security
  slug: eqvps-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: EQVPS Vulnerability Disclosure
  slug: eqvps-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: eqvps-com
tags:
- Private
- VPS
- Cryptocurrency
- NoKYC
- EU
website: https://eqvps.com/
---
