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
  - scopes
  - security
  trial: false
  try_now: true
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
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server for Units Studio. Agents connected through OAuth can import footage, request edits from a user's own clips, plan and make cartoons and films priced in credits, exp
  name: Units Studio MCP Server
  slug: units-studio-mcp
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/units/integrations/units-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/units-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/units/plans/units-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/units-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/units/changelog/units-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/units-changelog.yml
- group: design
  href: https://artifacts.apis.io/units/conventions/units-conventions.yml
  title: ''
  type: Conventions
  url: conventions/units-conventions.yml
- group: auth
  href: https://artifacts.apis.io/units/authentication/units-authentication.yml
  title: ''
  type: Authentication
  url: authentication/units-authentication.yml
- group: auth
  href: https://artifacts.apis.io/units/scopes/units-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/units-scopes.yml
- group: agent
  href: https://artifacts.apis.io/units/llms/units-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/units-llms.txt
- group: agent
  href: https://artifacts.apis.io/units/mcp/units-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/units-mcp.yml
- group: agent
  href: https://artifacts.apis.io/units/well-known/units-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/units-well-known.yml
- group: other
  href: https://artifacts.apis.io/units/hosts/units-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/units-hosts.yml
- group: other
  href: https://artifacts.apis.io/units/vendors/units-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/units-vendors.yml
- group: auth
  href: https://artifacts.apis.io/units/security/units-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/units-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://units.school
- group: start
  title: ''
  type: DeveloperPortal
  url: https://units.school/developers
- group: docs
  title: ''
  type: Documentation
  url: https://units.school/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://units.school/changelog
- group: operate
  title: ''
  type: Roadmap
  url: https://units.school/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://units.school/pricing
- group: start
  title: ''
  type: Login
  url: https://units.school/tutor/start?signin=1
- group: company
  title: ''
  type: Newsroom
  url: https://units.school/press
- group: commercial
  title: ''
  type: TermsOfService
  url: https://units.school/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://units.school/privacy
- group: company
  title: ''
  type: Partners
  url: https://units.school/partners
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://units.school/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://units.school/privacy
created: '2026-12-24'
description: 'Units (units.school, operated by GradeAssist, Inc.) is an AI-native online high school: a Ministry-inspected Ontario private school (BSID 881013) where students earn OSSD credits through interactive lessons coached by Gilbert, an AI tutor. Lessons are free and each credit course is paid once. The company also runs Units Studio, a video and cartoon production product that agents reach through a remote, OAuth-protected MCP server at units.school. Units does not offer a public REST API or webhooks.'
image: https://units.school/opengraph-image.png
layout: provider
mcp_servers:
- description: Remote MCP server for Units Studio, the video and cartoon production product served from units.school. The provider page lists the tools an agent can call; anything that spends credits waits for the u
  name: Units Studio MCP server
  slug: units-studio
modified: '2026-12-24'
name: Units
nav: Providers
network: true
overview: 'Units is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Online School, AI Tutoring, and Video Production.


  Units'' developer surface includes changelog, authentication, documentation, pricing, and 21 more developer resources.'
plans:
- name: Units Plans Pricing
  plan_count: 4
  slug: units-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Units Rate Limits
  slug: units-rate-limits
scopes:
- name: Units Scopes
  scope_count: 1
  slug: units-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.03
      facet: regulatory
      mean: 18.4
      score: 31.9
      weight: 0.15
    base: 28.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.55
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 76.7
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Units Authentication
  slug: units-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Units Domain Security
  slug: units-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: units
tags:
- Company
- Education
- Online School
- AI Tutoring
- Video Production
- MCP
website: https://units.school
---
