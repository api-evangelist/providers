---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: KreatorMesh Agentic Access
  operation_count: 1
  slug: kreatormesh-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Kreatormesh API provides access to platform connections and data.
  name: Kreatormesh API
  slug: api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/kreatormesh-com/agentic-access/kreatormesh-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kreatormesh-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kreatormesh-com/plans/kreatormesh-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kreatormesh-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kreatormesh-com/rules/kreatormesh-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kreatormesh-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kreatormesh-com/conformance/kreatormesh-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kreatormesh-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kreatormesh-com/llms/kreatormesh-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kreatormesh-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/kreatormesh-com/mcp/kreatormesh-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kreatormesh-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kreatormesh-com/well-known/kreatormesh-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kreatormesh-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kreatormesh-com/hosts/kreatormesh-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kreatormesh-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kreatormesh-com/vendors/kreatormesh-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kreatormesh-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://kreatormesh.com/login
- group: auth
  href: https://artifacts.apis.io/kreatormesh-com/security/kreatormesh-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kreatormesh-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kreatormesh.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kreatormesh.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://kreatormesh.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kreatormesh.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kreatormesh.com/privacy
- group: operate
  title: ''
  type: Help
  url: https://kreatormesh.com/help
created: '2026-11-14'
description: KreatorMesh offers a workspace that lets creators, agencies, and podcasters produce, schedule, and publish short‑form video and text posts to multiple social networks from a single interface. Users can upload or link long videos, have the system automatically cut and caption clips, set evergreen posts, and manage separate brand workspaces with encrypted OAuth connections.
image: https://kreatormesh.com/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.kreatormesh.com.
  name: KreatorMesh MCP Server
  slug: kreatormesh-com-mcp-yml
modified: '2026-11-14'
name: KreatorMesh
nav: Providers
network: true
overview: 'KreatorMesh is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social publishing, Multi‑channel scheduling, and Podcast clipping.


  The KreatorMesh catalog on APIs.io includes 1 Spectral governance ruleset.


  KreatorMesh''s developer surface includes documentation, pricing, and 15 more developer resources.'
plans:
- name: KreatorMesh Plans Pricing
  plan_count: 2
  slug: kreatormesh-com-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: KreatorMesh API Rules
  rule_count: 8
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 1
  slug: kreatormesh-com-rules
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 21.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.89
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.9
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kreatormesh-com/kreatormesh-com-2026-12-08T223450.png
security:
- kind: domain-security
  name: KreatorMesh Domain Security
  slug: kreatormesh-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kreatormesh-com
tags:
- Social publishing
- Multi‑channel scheduling
- Podcast clipping
website: https://kreatormesh.com/
---
