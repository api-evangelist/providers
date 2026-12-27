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
  band: agent-ready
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
    mcp_server: verified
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
  score: 29.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Fastero's first-party remote MCP server (Streamable HTTP, registry name com.fastero/fastero). Agents authenticate with OAuth, using dynamic client registration, or with a Fastero AI Agent Access key s
  name: Fastero MCP Server
  slug: fastero-mcp-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/fastero-com/authentication/fastero-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fastero-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fastero-com/scopes/fastero-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fastero-com-scopes.yml
- group: build
  href: https://artifacts.apis.io/fastero-com/integrations/fastero-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fastero-com-integration-edges.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://fastero.com/changelog
- group: commercial
  href: https://artifacts.apis.io/fastero-com/plans/fastero-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fastero-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fastero-com/llms/fastero-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fastero-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fastero-com/well-known/fastero-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fastero-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fastero-com/hosts/fastero-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fastero-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fastero-com/vendors/fastero-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fastero-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fastero.com/legal/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://app.fastero.com/signup?fresh=1
- group: auth
  title: ''
  type: Security
  url: https://fastero.com/platform/govern-operate/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fastero.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/fastero-com/security/fastero-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastero-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fastero.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://fastero.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://fastero.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://fastero.com/docs/connect-claude-mcp
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/fastero/fastero-mcp
created: '2026-11-08'
description: Fastero is an AI and data platform where people and AI agents work together on a team's data. It connects SQL databases and warehouses, Google Sheets, Amazon S3, uploaded files, Stripe, HubSpot and Xero, and hosts dashboards, Jupyter notebooks and Streamlit apps behind an organisation login. Claude Code, claude.ai and other MCP clients connect to Fastero's first-party remote MCP server to query data and build dashboards, reports and apps.
image: https://fastero.com/opengraph-image.png?62a3540456156b02
layout: provider
mcp_servers:
- description: Remote MCP server at api.fastero.com over streamable HTTP requiring OAuth.
  name: Fastero MCP server
  slug: fastero-mcp-server
modified: '2026-11-08'
name: Fastero
nav: Providers
network: true
overview: 'Fastero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Data Platform, Agents, and Dashboards.


  Fastero''s developer surface includes authentication, changelog, signup flow, pricing, engineering blog, documentation, and 13 more developer resources.'
plans:
- name: Fastero Plans Pricing
  plan_count: 3
  slug: fastero-com-plans-pricing
random_paper: 0
scopes:
- name: Fastero Scopes
  scope_count: 9
  slug: fastero-com-scopes
  summary_line: 9 scopes
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    base: 26.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.87
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.9
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Fastero Authentication
  slug: fastero-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Fastero Domain Security
  slug: fastero-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fastero-com
tags:
- Company
- Artificial Intelligence
- Data Platform
- Agents
- Dashboards
- Streamlit
website: https://fastero.com/
---
