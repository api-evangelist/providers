---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Read-only remote MCP server (Streamable HTTP, no key) returning the public trip data from the notebook: search trips by country, origin, length and constraints, fetch a full trip record, and read how '
  name: Está no Ir MCP Server
  slug: mcp-server
- description: Read-only A2A JSON-RPC endpoint (A2A 1.0 SendMessage and 0.3 message/send) that returns one fixed answer listing published trips and how to write in; real trip-idea, review-my-plan and plan-b requests
  name: Está no Ir A2A Agent
  slug: a2a
- description: 'Static CC BY 4.0 JSON datasets: all trips with itinerary, transport logic, where to stay and constraints; dated service changes; official attraction hours and ticket sources; and airport transfers and'
  name: Está no Ir Open Travel Data
  slug: open-data
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/estanoir-org/plans/estanoir-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/estanoir-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/estanoir-org/conventions/estanoir-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/estanoir-org-conventions.yml
- group: design
  href: https://artifacts.apis.io/estanoir-org/conformance/estanoir-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/estanoir-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/estanoir-org/llms/estanoir-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/estanoir-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/estanoir-org/well-known/estanoir-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/estanoir-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/estanoir-org/hosts/estanoir-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/estanoir-org-hosts.yml
- group: build
  href: https://artifacts.apis.io/estanoir-org/integrations/estanoir-org-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/estanoir-org-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/estanoir-org/vendors/estanoir-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/estanoir-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/estanoir-org/security/estanoir-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/estanoir-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://estanoir.org/
- group: docs
  title: ''
  type: Documentation
  url: https://estanoir.org/for-bots/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://estanoir.org/bots/
- group: start
  title: ''
  type: GettingStarted
  url: https://estanoir.org/for-bots/
- group: operate
  title: ''
  type: Support
  url: https://estanoir.org/caderno/contacto
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://estanoir.org/caderno/privacidade
- group: other
  title: ''
  type: X
  url: https://x.com/estanoirgrokme
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Santiago1971/estanoir-agents
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://estanoir.org/caderno/privacidade
created: '2026-12-24'
description: 'Está no Ir is a Portuguese travel notebook of short European trips (1-3 days) by train, boat, plane and on foot, planned at home and checked against official sources; it is a content project, not a travel agency, and sells or books nothing. Its Bot assistant exposes a read-only machine layer: a public MCP server (search_trips, get_trip, how_to_request), a read-only A2A JSON-RPC endpoint with a fixed answer and an Agent Card, CC BY 4.0 open JSON datasets (trips, service changes, attraction hours, getting around), and human-reviewed trip requests by email.'
image: https://estanoir.org/og.jpg
json_schemas:
- name: Está no Ir destination-level itinerary
  property_count: 16
  slug: estanoir-org-destination.schema
- name: Está no Ir trips catalogue
  property_count: 11
  slug: estanoir-org-trips.schema
layout: provider
mcp_servers:
- description: Remote MCP server at estanoir.org over streamable HTTP; 3 tools listed.
  name: Está no Ir MCP Server
  slug: esta-no-ir-trips
- description: ''
  name: Está no Ir MCP Server
  slug: mcp-json
modified: '2026-12-24'
name: Está no Ir
nav: Providers
network: true
overview: 'Está no Ir is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Trips, Portugal, and MCP.


  Está no Ir''s developer surface includes documentation, getting-started guide, support, and 15 more developer resources.'
plans:
- name: Está no Ir Plans Pricing
  plan_count: 1
  slug: estanoir-org-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Está no Ir Rate Limits
  slug: estanoir-org-rate-limits
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.2
      facet: regulatory
      mean: 13.3
      score: 12.0
      weight: 0.15
    base: 26.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.27
  coverage:
    artifact_dirs: 14
    catalog_earned: 57.0
    catalog_earned_first_party: 8.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 14.3
    developer_ergonomics: 34.9
    discoverability: 80.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Está no Ir Domain Security
  slug: estanoir-org-domain-security
  summary_line: TLSv1.3
slug: estanoir-org
tags:
- Company
- Travel
- Trips
- Portugal
- MCP
- A2A
- Open Data
- AI Agents
- Tourism
website: https://estanoir.org/
---
