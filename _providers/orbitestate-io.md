---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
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
  score: 6.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public remote MCP server (streamable HTTP, no sign-in) for Orbit Estate. Read-only tools return the official company facts, list or search the orbitestate.io site index and fetch any page as markdown;
  name: Orbit Estate MCP Server
  slug: orbit-estate-mcp-server
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/orbitestate-io/llms/orbitestate-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orbitestate-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/orbitestate-io/well-known/orbitestate-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orbitestate-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/orbitestate-io/hosts/orbitestate-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/orbitestate-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/orbitestate-io/vendors/orbitestate-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/orbitestate-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/orbitestate-io/security/orbitestate-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbitestate-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orbitestate.io/
- group: company
  title: ''
  type: Blog
  url: https://www.orbitestate.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orbitestate.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orbitestate.io/privacy
- group: company
  title: ''
  type: Careers
  url: https://www.orbitestate.io/careers
- group: operate
  title: ''
  type: Contact
  url: mailto:info@orbitestate.io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.orbitestate.io/privacy
created: '2026-12-25'
description: 'Orbit Estate turns new residential developments into interactive 3D explorers for developers, sales teams and estate agents selling off-plan: a 360-degree building turntable, apartment search, 3D interiors, 2D and 3D floor plans, views from every home, the surrounding neighbourhood and real-time 3D, all driven by the developer''s live price list and embedded on their website. It serves the US, UK, Canada, Australia, the Gulf, Ireland and the EU. Its developer surface is a public, no-sign-in remote MCP server that exposes company facts, the site index and any page as markdown, plus a confirmed demo-request tool and two agent skills.'
image: https://www.orbitestate.io/og/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.orbitestate.io over streamable HTTP; 4 tools listed.
  name: Orbit Estate MCP Server
  slug: orbit-estate-mcp-server
modified: '2026-12-25'
name: Orbit Estate
nav: Providers
network: true
overview: 'Orbit Estate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, 3D Visualization, and New Developments.


  Orbit Estate''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Orbit Estate Plans Pricing
  plan_count: 0
  slug: orbitestate-io-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 11.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orbit Estate Domain Security
  slug: orbitestate-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orbitestate-io
tags:
- Company
- Real Estate
- PropTech
- 3D Visualization
- New Developments
- MCP
- Agent Skills
website: https://orbitestate.io/
---
