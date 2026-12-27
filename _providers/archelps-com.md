---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Local stdio MCP server that loads systems and hardware engineering skills and performs bounded file operations (inspect, import requirements, validate and compare models, trace relationships, export a
  name: Arc Free Skills MCP Server
  slug: arc-free-skills-mcp
- description: OAuth-protected MCP resource for the hosted Arc engineering workspace, observed at api.archelps.com with RFC 9728 protected-resource metadata and an OAuth authorization server supporting dynamic clien
  name: Arc Engineering Workspace MCP
  slug: arc-workspace-mcp
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/archelps-com/authentication/archelps-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/archelps-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/archelps-com/scopes/archelps-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/archelps-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/archelps-com/conformance/archelps-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/archelps-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/archelps-com/llms/archelps-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/archelps-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/archelps-com/mcp/archelps-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/archelps-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/archelps-com/well-known/archelps-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/archelps-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/archelps-com/hosts/archelps-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/archelps-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/archelps-com/integrations/archelps-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/archelps-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/archelps-com/vendors/archelps-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/archelps-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/archelps-com/packages/archelps-com-packages.yml
  title: ''
  type: SDKs
  url: packages/archelps-com-packages.yml
- group: build
  href: https://artifacts.apis.io/archelps-com/packages/archelps-com-packages.yml
  title: ''
  type: Packages
  url: packages/archelps-com-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.archelps.com/
- group: auth
  href: https://artifacts.apis.io/archelps-com/security/archelps-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archelps-com-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.archelps.com/blog.html
- group: company
  title: ''
  type: BlogRSS
  url: https://www.archelps.com/blog.html/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ArcHelps
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/archelps
- group: operate
  title: ''
  type: Contact
  url: https://www.archelps.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.archelps.com/terms-and-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.archelps.com/privacy-policy.html
- group: other
  title: ''
  type: DataResidency
  url: https://www.archelps.com/security/
- group: other
  title: ''
  type: Subprocessors
  url: https://www.archelps.com/privacy-policy.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.archelps.com/privacy-policy.html
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.archelps.com/mcp
  - status: 403
    url: https://app.archelps.com/mcp
  - status: 200
    url: https://archelps.com/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Arc (ARC ARTIFICIAL INTELLIGENCE LTD, London, UK) builds AI procurement and sourcing software for robotics and hardware teams: agents check released BOMs against stock and open orders, find and qualify suppliers, run RFQs, compare quotes against should-cost models and draft purchase orders for buyer approval. Arc also publishes Arc Free Skills, a free MIT-licensed local MCP server and Agent Skills bundle for systems and hardware engineering (requirements, interfaces, budgets, verification), listed in the official MCP registry and distributed on PyPI. Its hosted engineering workspace exposes an OAuth-protected MCP resource.'
image: https://www.archelps.com/apple-touch-icon.png
layout: provider
mcp_servers:
- description: 100 systems and hardware engineering skills for requirements, interfaces, budgets and verification.
  name: io.github.ArcHelps/arc-free-skills
  slug: io-github-archelps-arc-free-skills
modified: '2026-12-24'
name: Arc
nav: Providers
network: true
overview: 'Arc is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Procurement, Robotics, and Artificial Intelligence.


  Arc''s developer surface includes authentication, engineering blog, and 21 more developer resources.'
plans:
- name: Arc Plans Pricing
  plan_count: 0
  slug: archelps-com-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Arc Rate Limits
  slug: archelps-com-rate-limits
scopes:
- name: Arc Scopes
  scope_count: 1
  slug: archelps-com-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.34
      facet: regulatory
      mean: 15.1
      score: 37.4
      weight: 0.15
    base: 20.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.43
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 55.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Arc Authentication
  slug: archelps-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Arc Domain Security
  slug: archelps-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: archelps-com
tags:
- Procurement
- Robotics
- Artificial Intelligence
website: https://www.archelps.com/
---
