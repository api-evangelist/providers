---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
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
api_count: 1
apis:
- description: Anonymous remote MCP connector (streamable HTTP) that lists LocalSpots cities, finds and reads curated places by city and category, drafts a one-day itinerary between two pins with times, walking or t
  name: LocalSpots MCP Server
  slug: localspots-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/localspots-io/rate-limits/localspots-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/localspots-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/localspots-io/plans/localspots-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/localspots-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/localspots-io/conventions/localspots-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/localspots-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/localspots-io/authentication/localspots-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/localspots-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/localspots-io/conformance/localspots-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/localspots-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/localspots-io/mcp/localspots-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/localspots-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/localspots-io/hosts/localspots-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/localspots-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/localspots-io/integrations/localspots-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/localspots-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/localspots-io/security/localspots-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/localspots-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://localspots.io/
- group: operate
  title: ''
  type: Support
  url: https://localspots.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://localspots.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://localspots.io/terms
- group: docs
  title: ''
  type: Documentation
  url: https://localspots.io/support
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://localspots.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://localspots.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://localspots.io/privacy
created: '2026-12-25'
description: LocalSpots is an independently run city-guide service whose iPhone app shows a map of places picked and annotated by local curators, builds walkable day plans from two pins, finds one open spot nearby, and lets groups plan trips together. It publishes a public, anonymous remote Model Context Protocol connector at https://localspots.io/mcp for ChatGPT, Claude and other assistants, exposing city listing, curated place search and detail, day-plan drafting and nearby-spot search. Cities include Amsterdam and Warsaw. There is no public REST API.
image: https://localspots.io/images/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at localspots.io over streamable HTTP; 5 tools listed.
  name: LocalSpots
  slug: localspots
modified: '2026-12-25'
name: LocalSpots
nav: Providers
network: true
overview: 'LocalSpots is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, City Guides, Itinerary Planning, Local Recommendations, and Maps.


  LocalSpots'' developer surface includes authentication, support, documentation, and 14 more developer resources.'
plans:
- name: LocalSpots Plans Pricing
  plan_count: 1
  slug: localspots-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: LocalSpots Rate Limits
  slug: localspots-io-rate-limits
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 23.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.77
  coverage:
    artifact_dirs: 13
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 68.3
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: LocalSpots Authentication
  slug: localspots-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LocalSpots Domain Security
  slug: localspots-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: localspots-io
tags:
- Travel
- City Guides
- Itinerary Planning
- Local Recommendations
- Maps
- MCP
- Consumer App
website: https://localspots.io/
---
