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
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'OAuth-protected remote MCP server for the Paces API documentation site (server card: Docs MCP, "Search and retrieve documentation", scope mcp:search). Separately, Paces announced the product Paces MCP'
  name: Paces Docs MCP
  slug: paces-docs-mcp
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/paces/authentication/paces-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paces-authentication.yml
- group: auth
  href: https://artifacts.apis.io/paces/scopes/paces-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/paces-scopes.yml
- group: agent
  href: https://artifacts.apis.io/paces/well-known/paces-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paces-well-known.yml
- group: other
  href: https://artifacts.apis.io/paces/hosts/paces-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/paces-hosts.yml
- group: build
  href: https://artifacts.apis.io/paces/integrations/paces-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/paces-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/paces/vendors/paces-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/paces-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.paces.com/
- group: auth
  href: https://artifacts.apis.io/paces/security/paces-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paces-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paces.com/
- group: company
  title: ''
  type: Blog
  url: https://www.paces.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.paces.com/news
- group: company
  title: ''
  type: About
  url: https://www.paces.com/about
- group: operate
  title: ''
  type: FAQ
  url: https://www.paces.com/faq
- group: start
  title: ''
  type: Login
  url: https://app.paces.ai/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pacesai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pacesai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@PacesLive
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/paces_ai
- group: company
  title: ''
  type: Careers
  url: https://jobs.gem.com/paces
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paces.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paces.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.paces.com/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://docs.paces.com/mcp
  - status: 200
    url: https://paces.com
  reason: partner-login
  state: gated
created: '2026-12-23'
description: Paces is a Brooklyn, New York software and services company that shows power and data center developers which projects to pursue. Its AI-enhanced platform draws on power, permitting, zoning, fiber and land datasets to find viable sites, de-risk interconnection and permitting, and order expert-reviewed diligence reports, and the Paces MCP connects that data to Claude, ChatGPT and customers' own agents. Backed by Y Combinator.
image: https://cdn.prod.website-files.com/69248afb395c78e6e7d25aac/69248afb395c78e6e7d25aeb_Square%20logo%20256.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at docs.paces.com over streamable HTTP requiring OAuth; 1 tool listed.
  name: Paces Docs MCP
  slug: paces-docs-mcp
modified: '2026-12-23'
name: Paces
nav: Providers
network: true
overview: 'Paces is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Renewable Energy, Data Center, and Site Selection.


  Paces'' developer surface includes authentication, documentation, engineering blog, FAQ, YouTube channel, and 17 more developer resources.'
plans:
- name: Paces Plans Pricing
  plan_count: 0
  slug: paces-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Paces Rate Limits
  slug: paces-rate-limits
scopes:
- name: Paces Scopes
  scope_count: 1
  slug: paces-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 13.2
      score: 23.2
      weight: 0.15
    base: 17.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.32
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 70.0
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Paces Authentication
  slug: paces-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Paces Domain Security
  slug: paces-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paces
tags:
- Company
- Energy
- Renewable Energy
- Data Center
- Site Selection
- Permitting
- Geospatial
- MCP
- Artificial Intelligence
website: https://www.paces.com/
---
