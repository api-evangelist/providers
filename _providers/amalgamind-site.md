---
access_model:
  confidence: medium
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
    auth_clarity: bearer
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote MCP server (streamable HTTP) that lets a user's own AI read, draft, file and hand off work in their Amalgamind portal as that user. Reads cover portals, jobs, records, arrivals, files, calendar
  name: Amalgamind Portal MCP Server
  slug: amalgamind-mcp
- description: 'Open, read-only remote MCP server for Amalgamind''s free library: the book Everything Is Words, skills, laws and plays. Tools list the shelves, search items and read an item in pages. No sign-in requir'
  name: The Rebel Knowledge Network (Library MCP Server)
  slug: library-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/amalgamind-site/plans/amalgamind-site-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amalgamind-site-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/amalgamind-site/authentication/amalgamind-site-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amalgamind-site-authentication.yml
- group: agent
  href: https://artifacts.apis.io/amalgamind-site/llms/amalgamind-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amalgamind-site-llms.txt
- group: agent
  href: https://artifacts.apis.io/amalgamind-site/well-known/amalgamind-site-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amalgamind-site-well-known.yml
- group: other
  href: https://artifacts.apis.io/amalgamind-site/hosts/amalgamind-site-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/amalgamind-site-hosts.yml
- group: build
  href: https://artifacts.apis.io/amalgamind-site/integrations/amalgamind-site-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/amalgamind-site-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amalgamind-site/vendors/amalgamind-site-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/amalgamind-site-vendors.yml
- group: auth
  href: https://artifacts.apis.io/amalgamind-site/security/amalgamind-site-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amalgamind-site-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amalgamind.site/
- group: docs
  title: ''
  type: Documentation
  url: https://amalgamind.site/connector
- group: commercial
  title: ''
  type: Pricing
  url: https://amalgamind.site/shop
- group: start
  title: ''
  type: Login
  url: https://app.amalgamind.site/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://amalgamind.site/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://amalgamind.site/legal/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ScribbleSoft
- group: other
  title: ''
  type: Subprocessors
  url: https://amalgamind.site/legal/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://amalgamind.site/legal/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://amalgamind.site/legal/ai-safety
- group: other
  title: ''
  type: ExitAssistance
  url: https://amalgamind.site/legal/terms
- group: operate
  title: ''
  type: IncidentNotification
  url: https://amalgamind.site/legal/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://amalgamind.site/mcp
  - status: 401
    url: https://app.amalgamind.site/mcp
  - status: 200
    url: https://amalgamind.site/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Amalgamind, published by ScribbleSoft, LLC and built by Brian Baskin on the Use Your Words method from his book Everything Is Words, turns how a team describes its work into AI agents that draft, file and hand off documents such as field observations, daily activity reports, job briefings and procedures, with a person approving the result. Each customer gets a portal, and a remote MCP connector lets a user's own AI read and write in that portal as them under OAuth. A second, open MCP server, the Rebel Knowledge Network, serves the free library with no sign-in.
image: https://amalgamind.site/book/share-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.amalgamind.site requiring OAuth; 61 tools listed.
  name: Amalgamind MCP Server
  slug: amalgamind-site-mcp-yml
modified: '2026-12-24'
name: Amalgamind
nav: Providers
network: true
overview: 'Amalgamind is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Agents, Construction, Documents, and MCP.


  Amalgamind''s developer surface includes authentication, documentation, pricing, and 17 more developer resources.'
plans:
- name: Amalgamind Plans Pricing
  plan_count: 5
  slug: amalgamind-site-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Amalgamind Rate Limits
  slug: amalgamind-site-rate-limits
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 17.9
      score: 30.0
      weight: 0.15
    base: 24.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Amalgamind Authentication
  slug: amalgamind-site-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Amalgamind Domain Security
  slug: amalgamind-site-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: amalgamind-site
tags:
- AI Agents
- Agents
- Construction
- Documents
- MCP
- Safety
- Subscription Service
- Voice AI
- Workflows
website: https://amalgamind.site/
---
