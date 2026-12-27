---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 25.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Official remote MCP server for Haulista Load Assistant. Tools cover account context, saved trucks, containers and pallets, loading-plan calculation without saving, and creating, updating, relabelling '
  name: Haulista Load Assistant MCP Server
  slug: haulista-load-assistant-mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/haulista-io/plans/haulista-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/haulista-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/haulista-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/haulista-io/conventions/haulista-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/haulista-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/haulista-io/authentication/haulista-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/haulista-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/haulista-io/scopes/haulista-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/haulista-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/haulista-io/conformance/haulista-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/haulista-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/haulista-io/llms/haulista-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/haulista-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/haulista-io/well-known/haulista-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/haulista-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/haulista-io/hosts/haulista-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/haulista-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/haulista-io/vendors/haulista-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/haulista-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://haulista.io/
- group: auth
  href: https://artifacts.apis.io/haulista-io/security/haulista-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haulista-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://haulista.io/ai/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://haulista.io/pricing/load-assistant
- group: start
  title: ''
  type: SignUp
  url: https://haulista.io/register
- group: start
  title: ''
  type: Login
  url: https://haulista.io/login
- group: operate
  title: ''
  type: Support
  url: https://haulista.io/support
- group: operate
  title: ''
  type: FAQ
  url: https://haulista.io/faq
- group: company
  title: ''
  type: About
  url: https://haulista.io/about
- group: company
  title: ''
  type: Blog
  url: https://haulista.io/load-planning
- group: commercial
  title: ''
  type: TermsOfService
  url: https://haulista.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://haulista.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://haulista.io/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/haulista
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/haulista
- group: learn
  title: ''
  type: YouTube
  url: https://youtube.com/@haulista_io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://haulista.io/privacy
created: '2026-12-25'
description: Haulista is a Netherlands-based load-planning software company whose Haulista Load Assistant calculates which trucks or containers a shipment needs, how many are required, and how the cargo should be loaded, including mixed cargo, stacking rules, center of gravity and axle loads. It is built for transport planners, freight forwarders, carriers and shippers. Haulista publishes an official remote MCP server (Streamable HTTP, OAuth 2.0 with PKCE and dynamic client registration) listed in the official MCP registry, plus a published Agent Skill and llms.txt, so AI assistants can calculate loads and manage saved equipment and loading plans.
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.haulista.io over streamable HTTP requiring OAuth; 11 tools listed.
  name: Haulista Load Assistant MCP Server
  slug: io-haulista-load-assistant
modified: '2026-12-25'
name: Haulista
nav: Providers
network: true
overview: 'Haulista is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Load Planning, Transportation, and Freight.


  Haulista''s developer surface includes authentication, documentation, pricing, signup flow, support, FAQ, engineering blog, and 20 more developer resources.'
plans:
- name: Haulista Plans Pricing
  plan_count: 4
  slug: haulista-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Haulista Rate Limits
  slug: haulista-io-rate-limits
scopes:
- name: Haulista Scopes
  scope_count: 7
  slug: haulista-io-scopes
  summary_line: 7 scopes
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    base: 29.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.12
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Haulista Authentication
  slug: haulista-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Haulista Domain Security
  slug: haulista-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: haulista
  slug: haulista-io-haulista
  url: https://artifacts.apis.io/haulista-io/skills/haulista-io-haulista.md
slug: haulista-io
tags:
- Company
- Logistics
- Load Planning
- Transportation
- Freight
- MCP
- Supply Chain
- Trucking
website: https://haulista.io/
---
