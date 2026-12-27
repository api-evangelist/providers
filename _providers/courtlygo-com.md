---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 15.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Open (no key or sign-in), read-only remote MCP server over HTTP that lets AI assistants search tennis, pickleball and padel courts in covered cities or around a point (search_courts), open one court r
  name: CourtlyGo MCP Server
  slug: courtlygo-mcp-server
- description: Free per-city JSON data files of tennis, pickleball and padel court venues (license, source, data_date, city, state, country, venues), downloadable under ODbL 1.0 from https://courtlygo.com/data/<city
  name: CourtlyGo City Data Files
  slug: courtlygo-city-data-files
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/courtlygo-com/rate-limits/courtlygo-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/courtlygo-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/courtlygo-com/plans/courtlygo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/courtlygo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/courtlygo-com/conventions/courtlygo-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/courtlygo-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/courtlygo-com/authentication/courtlygo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/courtlygo-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/courtlygo-com/lifecycle/courtlygo-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/courtlygo-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/courtlygo-com/lifecycle/courtlygo-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/courtlygo-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/courtlygo-com/llms/courtlygo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/courtlygo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/courtlygo-com/mcp/courtlygo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/courtlygo-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/courtlygo-com/hosts/courtlygo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/courtlygo-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/courtlygo-com/integrations/courtlygo-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/courtlygo-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/courtlygo-com/security/courtlygo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/courtlygo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://courtlygo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://courtlygo.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://courtlygo.com/data
- group: operate
  title: ''
  type: Support
  url: https://courtlygo.com/about#contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://courtlygo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://courtlygo.com/privacy
- group: commercial
  href: https://artifacts.apis.io/courtlygo-com/terms/courtlygo-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/courtlygo-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/courtlygo-com/privacy/courtlygo-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/courtlygo-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/courtlygo-com/eligibility/courtlygo-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/courtlygo-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/courtlygo-com/ai-preferences/courtlygo-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/courtlygo-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/courtlygo-com/data-license/courtlygo-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/courtlygo-com-data-license.yml
created: '2026-11-04'
description: CourtlyGo is a free directory of tennis, pickleball and padel courts and an open, structured court database for AI assistants and apps, listing 30,000+ courts in 27 countries with the goal of every court in the world. Court data comes from OpenStreetMap and is published under the ODbL. Developers and AI agents can query it through a live remote MCP server at https://courtlygo.com/mcp (search courts, open one record) or download free per-city JSON data files.
examples:
- key_count: 10
  name: CourtlyGo Austin Tx City Data
  slug: courtlygo-com-austin-tx-city-data
image: https://courtlygo.com/assets/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at courtlygo.com; 3 tools listed.
  name: CourtlyGo MCP Server
  slug: courtlygo
modified: '2026-11-04'
name: CourtlyGo
nav: Providers
network: true
overview: 'CourtlyGo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Tennis, Pickleball, and Padel.


  CourtlyGo''s developer surface includes authentication, documentation, support, and 19 more developer resources.'
plans:
- name: CourtlyGo Plans Pricing
  plan_count: 2
  slug: courtlygo-com-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: CourtlyGo Rate Limits
  slug: courtlygo-com-rate-limits
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 13.3
      score: 15.2
      weight: 0.15
    base: 29.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.9
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 29.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CourtlyGo Authentication
  slug: courtlygo-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CourtlyGo Domain Security
  slug: courtlygo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: courtlygo-com
tags:
- Company
- Sports
- Tennis
- Pickleball
- Padel
- Open Data
- OpenStreetMap
- MCP
- AI Agents
- Geolocation
website: https://courtlygo.com/
---
