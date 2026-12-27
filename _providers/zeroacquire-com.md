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
  band: agent-aware
  dimensions:
    agent_card: conformant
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
  score: 10.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/zeroacquire-com/plans/zeroacquire-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zeroacquire-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/zeroacquire-com/llms/zeroacquire-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zeroacquire-com-llms.txt
- group: other
  href: https://artifacts.apis.io/zeroacquire-com/a2a/zeroacquire-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zeroacquire-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/zeroacquire-com/mcp/zeroacquire-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zeroacquire-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/zeroacquire-com/hosts/zeroacquire-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zeroacquire-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zeroacquire-com/vendors/zeroacquire-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zeroacquire-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zeroacquire.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zeroacquire.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://zeroacquire.com/pricing
- group: auth
  href: https://artifacts.apis.io/zeroacquire-com/security/zeroacquire-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeroacquire-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zeroacquire.com/
coverage:
  checked: '2026-11-29'
  detail: API access is mentioned but requires a paid plan and login, with no public endpoints discoverable.
  evidence:
  - status: 200
    url: https://zeroacquire.com/pricing
  reason: auth-required
  state: gated
created: '2026-11-29'
description: ZeroAcquire is a platform that enables the acquisition of micro‑startups and digital assets with zero upfront cash. It offers deal‑scan tools, creative deal structures, private funding connections, and a marketplace for founders and investors to list, evaluate, and close acquisitions. The service provides templates, term‑sheet tools, and access to vetted lenders, aiming to simplify buying and selling digital businesses without requiring initial capital.
image: https://zeroacquire.com/opengraph-image?7f004cb0fe68399f
layout: provider
mcp_servers:
- description: Remote MCP server at zeroacquire.com.
  name: ZeroAcquire MCP Server
  slug: zeroacquire-com-mcp-yml
modified: '2026-11-29'
name: ZeroAcquire
nav: Providers
network: true
overview: 'ZeroAcquire is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Startups, Acquisition, and Funding.


  ZeroAcquire''s developer surface includes pricing and 10 more developer resources.'
plans:
- name: ZeroAcquire Plans Pricing
  plan_count: 3
  slug: zeroacquire-com-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.23
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ZeroAcquire Domain Security
  slug: zeroacquire-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zeroacquire-com
tags:
- Company
- Marketplace
- Startups
- Acquisition
- Funding
- Software-as-a-Service
website: https://zeroacquire.com/
---
