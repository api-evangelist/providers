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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/tryalpy-com/plans/tryalpy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tryalpy-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tryalpy-com/llms/tryalpy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tryalpy-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tryalpy-com/mcp/tryalpy-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tryalpy-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tryalpy-com/well-known/tryalpy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tryalpy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tryalpy-com/hosts/tryalpy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tryalpy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tryalpy-com/vendors/tryalpy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tryalpy-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tryalpy-com/security/tryalpy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tryalpy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryalpy.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://tryalpy.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryalpy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryalpy.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://tryalpy.com/about
coverage:
  checked: '2026-11-27'
  detail: No machine‑readable API contract (OpenAPI/AsyncAPI/GraphQL) was found despite the site being publicly accessible.
  evidence:
  - status: 200
    url: https://tryalpy.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Alpy AI provides an automated service that transforms text scripts into illustrated, faceless YouTube videos using AI-generated voices and simple hand‑drawn‑style animations. Users input a script, choose an AI voice or upload their own, and receive a complete video with consistent characters, title, description, and thumbnail, ready for publishing without any animation skills or camera work.
image: https://tryalpy.com/og/alpy-hero.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at tryalpy.com.
  name: Alpy AI MCP Server
  slug: tryalpy-com-mcp-yml
modified: '2026-11-27'
name: Alpy AI
nav: Providers
network: true
overview: 'Alpy AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video Generation, Automation, No-Code, and Faceless You Tube.


  Alpy AI''s developer surface includes pricing, getting-started guide, and 10 more developer resources.'
plans:
- name: Alpy AI Plans Pricing
  plan_count: 3
  slug: tryalpy-com-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 18.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.04
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 11.6
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 17.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Alpy AI Domain Security
  slug: tryalpy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tryalpy-com
tags:
- Artificial Intelligence
- Video Generation
- Automation
- No-Code
- Faceless You Tube
website: https://tryalpy.com/
---
