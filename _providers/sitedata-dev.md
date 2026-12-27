---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: half
    consent_identity: signal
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
    rate_limit_signal: false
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
- description: SiteData provides SEO and traffic intelligence data via its API, but no machine‑readable contract was found.
  name: SiteData API
  slug: sitedata-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/sitedata-dev/plans/sitedata-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sitedata-dev-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/sitedata-dev/cli/sitedata-dev-cli.yml
  title: ''
  type: CLI
  url: cli/sitedata-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/sitedata-dev/changelog/sitedata-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sitedata-dev-changelog.yml
- group: agent
  href: https://artifacts.apis.io/sitedata-dev/llms/sitedata-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sitedata-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/sitedata-dev/mcp/sitedata-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sitedata-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sitedata-dev/well-known/sitedata-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sitedata-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/sitedata-dev/hosts/sitedata-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sitedata-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/sitedata-dev/vendors/sitedata-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sitedata-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sitedata.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sitedata.dev/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://sitedata.dev/release-notes
- group: auth
  href: https://artifacts.apis.io/sitedata-dev/security/sitedata-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sitedata-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sitedata.dev/
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was discoverable on the provider's API host.
  evidence:
  - status: 404
    url: https://api.sitedata.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: SiteData offers SEO, advertising, and traffic intelligence services, delivering comprehensive analytics and insights to help businesses optimize their online presence, understand visitor behavior, and improve ad performance across multiple platforms. The platform aggregates data from various sources, providing actionable metrics, competitive analysis, and tools for strategic decision‑making in digital marketing.
image: https://sitedata.dev/share.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sitedata.dev requiring an API key.
  name: SiteData MCP Server
  slug: sitedata-dev-mcp-yml
modified: '2026-11-25'
name: SiteData
nav: Providers
network: true
overview: 'SiteData is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Advertising, Traffic Intelligence, Analytics, and Marketing.


  SiteData''s developer surface includes CLI, changelog, and 11 more developer resources.'
plans:
- name: SiteData Plans Pricing
  plan_count: 3
  slug: sitedata-dev-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 18.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.92
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SiteData Domain Security
  slug: sitedata-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sitedata-dev
tags:
- SEO
- Advertising
- Traffic Intelligence
- Analytics
- Marketing
website: https://sitedata.dev/
---
