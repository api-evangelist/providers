---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Junely provides a platform for after‑school programs and camps; the API is undocumented publicly.
  name: Junely API
  slug: api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/junely-co/llms/junely-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/junely-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/junely-co/mcp/junely-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/junely-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/junely-co/well-known/junely-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/junely-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/junely-co/hosts/junely-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/junely-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/junely-co/vendors/junely-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/junely-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://junely.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://junely.co/privacy
- group: auth
  href: https://artifacts.apis.io/junely-co/security/junely-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/junely-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://junely.co/
coverage:
  checked: '2026-11-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract discovered despite public docs host.
  evidence:
  - status: 405
    url: https://junely.co/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Junely operates a platform for Colorado kids' after‑school programs and summer camps, offering searchable listings across the state. The site provides details on camp locations, activities, dates, pricing, and allows providers to submit their programs. Operated by Lexonomy LLC in Denver, CO, Junely aims to connect families with local educational and recreational opportunities.
image: https://junely.co/og.png?v=2
layout: provider
mcp_servers:
- description: Remote MCP server at junely.co.
  name: Junely MCP Server
  slug: junely-co-mcp-yml
modified: '2026-11-13'
name: Junely
nav: Providers
network: true
overview: Junely is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Kids, Education, Colorado, Camps, and After‑School.
random_paper: 38
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 18.4
      score: 16.3
      weight: 0.15
    base: 10.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.76
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/junely-co/junely-co-2026-12-08T222121.png
security:
- kind: domain-security
  name: Junely Domain Security
  slug: junely-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: junely-co
tags:
- Kids
- Education
- Colorado
- Camps
- After‑School
website: https://junely.co/
---
