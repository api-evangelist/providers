---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/kernora-ai/plans/kernora-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kernora-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://kernora.ai/security
- group: agent
  href: https://artifacts.apis.io/kernora-ai/mcp/kernora-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kernora-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/kernora-ai/hosts/kernora-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kernora-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/kernora-ai/vendors/kernora-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kernora-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kernora.ai/terms.html
- group: auth
  title: ''
  type: Security
  url: https://kernora.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kernora.ai/privacy.html
- group: start
  title: ''
  type: GettingStarted
  url: https://kernora.ai/blog/kiro-quick-start
- group: auth
  href: https://artifacts.apis.io/kernora-ai/security/kernora-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kernora-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kernora-ai/security/kernora-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kernora-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kernora-ai/security/kernora-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kernora-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kernora.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://kernora.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://kernora.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://kernora.ai/blog
coverage:
  checked: '2026-11-13'
  detail: Provider only offers an MCP endpoint without a public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec.
  evidence:
  - status: 200
    url: https://agentsec.kernora.ai/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Kernora builds Nora – the grounding and verification layer for AI work. It captures company, product, and project decisions as they evolve, grounds every AI action in the current ones, retires stale ones automatically, and verifies output against them. This enables AI agents to follow up‑to‑date rules, facts, and standards, providing transparent, auditable results across Claude, Cursor, and Copilot.
image: https://kernora.ai/assets/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at agentsec.kernora.ai.
  name: Kernora MCP Server
  slug: kernora-ai-mcp-yml
modified: '2026-11-13'
name: Kernora
nav: Providers
network: true
overview: 'Kernora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Grounding, Verification, Decision Management, and Platform.


  Kernora''s developer surface includes getting-started guide, documentation, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Kernora Plans Pricing
  plan_count: 4
  slug: kernora-ai-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 23.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.1
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 51.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kernora-ai/kernora-ai-2026-12-08T222636.png
security:
- kind: domain-security
  name: Kernora Domain Security
  slug: kernora-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Kernora Vulnerability Disclosure
  slug: kernora-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Kernora Trust Center
  slug: kernora-ai-trust-center
  summary_line: SOC 2
slug: kernora-ai
tags:
- Artificial Intelligence
- Grounding
- Verification
- Decision Management
- Platform
website: https://kernora.ai/
---
