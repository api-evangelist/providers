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
- description: Remote MCP server listed in the official MCP Registry as io.aiconcierge/opportunity-assessment and hosted on Cofr's mcp.cofr.io infrastructure. The plugin, authored by AI Concierge, runs AI opportunit
  name: AI Opportunity Assessment (Cofr-hosted MCP server)
  slug: ai-opportunity-assessment-mcp
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/cofr-io/scopes/cofr-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cofr-io-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/cofr-io/plans/cofr-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cofr-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cofr-io/changelog/cofr-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cofr-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/cofr-io/security/cofr-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cofr-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cofr-io/authentication/cofr-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cofr-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/cofr-io/well-known/cofr-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cofr-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cofr-io/hosts/cofr-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cofr-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cofr-io/integrations/cofr-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cofr-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cofr-io/vendors/cofr-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cofr-io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.cofr.io/trust
- group: company
  title: ''
  type: Website
  url: https://www.cofr.io/
- group: auth
  href: https://artifacts.apis.io/cofr-io/security/cofr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cofr-io-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cofr.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cofr.io/trust/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.cofr.io/?mode=signup
- group: start
  title: ''
  type: Login
  url: https://app.cofr.io/?mode=signin
- group: operate
  title: ''
  type: Contact
  url: https://www.cofr.io/contact
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.cofr.io/updates
- group: other
  title: ''
  type: Subprocessors
  url: https://www.cofr.io/trust/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.cofr.io/trust/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.cofr.io/mcp/v1
  - status: 200
    url: https://cofr.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Cofr (cofr.io, "Cofr from Sprint0") is a hosted platform for consultants, agencies and specialist teams to package their method as AI workflows and deliver them to clients inside ChatGPT, Claude, Cursor and other MCP-compatible tools. Specialists vault skills, connect client systems through pre-built connectors (Supabase, Firebase, PostgreSQL), and Cofr hosts the resulting plugins as remote MCP services with OAuth or scoped install credentials, usage logs and per-client deployments. This record was harvested from the official MCP Registry entry io.aiconcierge/opportunity-assessment ("AI Opportunity Assessment"), a third-party AI Concierge plugin served from Cofr's mcp.cofr.io host; it is profiled here as Cofr, the operator of that host.
image: https://www.cofr.io/favicon-white.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at 09vyfnjv.mcp.cofr.io; 7 tools listed.
  name: 'Cofr-hosted MCP server: AI Opportunity Assessment'
  slug: ai-opportunity-assessment
modified: '2026-12-24'
name: Cofr
nav: Providers
network: true
overview: 'Cofr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Consulting, and AI Workflows.


  Cofr''s developer surface includes changelog, authentication, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Cofr Plans Pricing
  plan_count: 4
  slug: cofr-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Cofr Rate Limits
  slug: cofr-io-rate-limits
scopes:
- name: Cofr Scopes
  scope_count: 1
  slug: cofr-io-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 22.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.58
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 68.3
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cofr Authentication
  slug: cofr-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Cofr Domain Security
  slug: cofr-io-domain-security
  summary_line: TLSv1.3 · DNSSEC
- kind: trust-center
  name: Cofr Trust Center
  slug: cofr-io-trust-center
  summary_line: trust center published
slug: cofr-io
tags:
- Company
- MCP
- AI Agents
- Consulting
- AI Workflows
- Hosting
website: https://www.cofr.io/
---
