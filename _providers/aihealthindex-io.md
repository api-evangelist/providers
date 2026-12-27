---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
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
  score: 12.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Free, read-only remote MCP server (Streamable HTTP, no sign-in) for searching healthcare AI vendors, reading their axis-by-axis grades and pricing, comparing vendors, finding alternatives, reading gui
  name: AI Health Index MCP Server
  slug: mcp-server
- description: RSS 2.0 feeds of the AI Health Index change log, the dated and sourced record of what healthcare AI vendors ship and change, for the whole index and for each category, reusable with a visible link bac
  name: AI Health Index Change Log RSS Feeds
  slug: change-log-feeds
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/aihealthindex-io/rate-limits/aihealthindex-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aihealthindex-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aihealthindex-io/plans/aihealthindex-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aihealthindex-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aihealthindex-io/conventions/aihealthindex-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aihealthindex-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aihealthindex-io/authentication/aihealthindex-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aihealthindex-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/aihealthindex-io/conformance/aihealthindex-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aihealthindex-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aihealthindex-io/llms/aihealthindex-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aihealthindex-io-llms.txt
- group: other
  href: https://artifacts.apis.io/aihealthindex-io/hosts/aihealthindex-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aihealthindex-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/aihealthindex-io/integrations/aihealthindex-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aihealthindex-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aihealthindex-io/vendors/aihealthindex-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aihealthindex-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://aihealthindex.io/
- group: auth
  href: https://artifacts.apis.io/aihealthindex-io/security/aihealthindex-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aihealthindex-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://aihealthindex.io/use-this-data
- group: operate
  title: ''
  type: Support
  url: https://aihealthindex.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aihealthindex.io/use-this-data
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://aihealthindex.io/mcp
  - status: 200
    url: https://aihealthindex.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: AI Health Index is an independent research index of healthcare AI vendors based in Austin, Texas. It grades each vendor A to D on fifteen fixed capability axes (AI capability, regulatory and compliance posture, integration depth and commercial transparency) from public evidence, publishes head-to-head comparisons, category landscapes, pricing research and a dated, sourced change log, and exposes the whole index through a free, read-only remote MCP server and RSS feeds with no account or API key.
image: https://media.base44.com/images/public/6a538e7160142768cb3a8e3c/9aca05081_aih-logo-512.png/v1/fill/w_1200,h_630/9aca05081_aih-logo-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at aihealthindex.io; 12 tools listed.
  name: AI Health Index MCP Server
  slug: ai-health-index
modified: '2026-12-24'
name: AI Health Index
nav: Providers
network: true
overview: 'AI Health Index is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, MCP, and Research.


  AI Health Index''s developer surface includes authentication, documentation, support, and 11 more developer resources.'
plans:
- name: AI Health Index Plans Pricing
  plan_count: 1
  slug: aihealthindex-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: AI Health Index Rate Limits
  slug: aihealthindex-io-rate-limits
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 12.1
      score: 12.3
      weight: 0.15
    base: 22.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.4
  coverage:
    artifact_dirs: 13
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AI Health Index Authentication
  slug: aihealthindex-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AI Health Index Domain Security
  slug: aihealthindex-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aihealthindex-io
tags:
- Company
- Healthcare
- Artificial Intelligence
- MCP
- Research
- Vendor Ratings
- RSS
website: https://aihealthindex.io/
---
