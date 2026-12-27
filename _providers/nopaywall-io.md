---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Public, read-only JSON API returning the current nopaywall catalog of checked free AI offers, filterable by category (llm, student, api, generation, other), card requirement, region, added-since date '
  name: nopaywall Offers JSON API
  slug: nopaywall-offers-api
- description: Read-only remote MCP server (streamable HTTP) that lets AI assistants search the nopaywall catalog of free AI offers and free model API providers, fetch a single offer and list categories. No authenti
  name: nopaywall MCP Server
  slug: nopaywall-mcp-server
artifact_total: 7
common:
- group: start
  title: ''
  type: SignUp
  url: https://nopaywall.io/freebies/offers/register1-eviews-com-lite-other-eviews-student-lite-1c4bfa
- group: operate
  href: https://artifacts.apis.io/nopaywall-io/rate-limits/nopaywall-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nopaywall-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nopaywall-io/plans/nopaywall-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nopaywall-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nopaywall-io/conventions/nopaywall-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nopaywall-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nopaywall-io/authentication/nopaywall-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nopaywall-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/nopaywall-io/conformance/nopaywall-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nopaywall-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nopaywall-io/llms/nopaywall-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nopaywall-io-llms.txt
- group: other
  href: https://artifacts.apis.io/nopaywall-io/a2a/nopaywall-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nopaywall-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/nopaywall-io/mcp/nopaywall-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nopaywall-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nopaywall-io/mcp/nopaywall-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nopaywall-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/nopaywall-io/hosts/nopaywall-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nopaywall-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/nopaywall-io/integrations/nopaywall-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nopaywall-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nopaywall-io/vendors/nopaywall-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nopaywall-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nopaywall-io/security/nopaywall-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nopaywall-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nopaywall.io/
- group: docs
  title: ''
  type: Documentation
  url: https://nopaywall.io/for-agents
- group: company
  title: ''
  type: About
  url: https://nopaywall.io/info
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nopaywall.io/privacy
- group: other
  title: ''
  type: AtomFeed
  url: https://nopaywall.io/feed.xml
- group: other
  title: ''
  type: X
  url: https://x.com/npaywall
- group: other
  title: ''
  type: Email
  url: mailto:partnership@nopaywall.io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://nopaywall.io/privacy
created: '2026-12-25'
description: nopaywall (nopaywall.io) is a public, checked catalog of free AI offers, free model API providers, student plans, generation limits and free or open alternatives to paid AI tools. It exposes the same catalog to software and AI agents as a public read-only JSON API (/offers.json), an Atom feed (/feed.xml) and a read-only remote MCP server (/mcp), all usable without an account or API key.
image: https://nopaywall.io/og-homepage-20261004.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at nopaywall.io over streamable HTTP; 4 tools listed.
  name: nopaywall MCP Server
  slug: nopaywall
modified: '2026-12-25'
name: nopaywall
nav: Providers
network: true
overview: 'nopaywall is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Catalog, Free Tier, and MCP.


  nopaywall''s developer surface includes signup flow, authentication, documentation, and 19 more developer resources.'
plans:
- name: nopaywall Plans Pricing
  plan_count: 1
  slug: nopaywall-io-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: nopaywall Rate Limits
  slug: nopaywall-io-rate-limits
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 13.3
      score: 20.5
      weight: 0.15
    base: 23.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.65
  coverage:
    artifact_dirs: 14
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: nopaywall Authentication
  slug: nopaywall-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: nopaywall Domain Security
  slug: nopaywall-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nopaywall-io
tags:
- Company
- Artificial Intelligence
- Catalog
- Free Tier
- MCP
- Open Data
- Directories
website: https://nopaywall.io/
---
