---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Open Call Portal provides a platform for venues and event hosts to post open calls and connect with talent such as DJs, live bands, performers, and event crew.
  name: Open Call Portal API
  slug: open-call-portal-api
- description: 'Open Call Portal API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Open Call Portal API
  slug: opencallportal-com-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/opencallportal-com/rules/opencallportal-com-rules.yml
  title: ''
  type: Spectral
  url: rules/opencallportal-com-rules.yml
- group: design
  href: https://artifacts.apis.io/opencallportal-com/json-ld/opencallportal-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opencallportal-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/opencallportal-com/vocabulary/opencallportal-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opencallportal-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/opencallportal-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opencallportal-com/data-model/opencallportal-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opencallportal-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/opencallportal-com/conformance/opencallportal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opencallportal-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opencallportal-com/llms/opencallportal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opencallportal-com-llms.txt
- group: build
  href: https://artifacts.apis.io/opencallportal-com/mcp/opencallportal-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/opencallportal-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/opencallportal-com/mcp/opencallportal-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opencallportal-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/opencallportal-com/well-known/opencallportal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opencallportal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/opencallportal-com/hosts/opencallportal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opencallportal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/opencallportal-com/vendors/opencallportal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opencallportal-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://opencallportal.com/developers
- group: auth
  href: https://artifacts.apis.io/opencallportal-com/security/opencallportal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opencallportal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opencallportal.com/
- group: company
  title: ''
  type: Blog
  url: https://opencallportal.com/blog
- group: company
  title: ''
  type: About
  url: https://opencallportal.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opencallportal.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opencallportal.com/terms
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found on the provider's site.
  evidence:
  - status: 200
    url: https://opencallportal.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Open Call Portal is a platform that connects venues and event hosts with talent worldwide, including DJs, live bands, performers, organizers, event crew, and suppliers. Users can post open calls for free, browse location‑based opportunities across entertainment, events, hospitality, creative work, and community activities, and manage responses privately.
image: https://opencallportal.com/opengraph.jpg
json_schemas:
- name: PostApiAgentPrepareListingFormRequest
  property_count: 4
  slug: opencallportal-com-post-api-agent-prepare-listing-form-request
jsonld:
- class_count: 1
  name: Opencallportal Com Context
  property_count: 4
  slug: opencallportal-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at opencallportal.com.
  name: Open Call Portal MCP Server
  slug: opencallportal-com-mcp-yml
modified: '2026-11-19'
name: Open Call Portal
nav: Providers
network: true
overview: 'Open Call Portal is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Event, Talent Marketplace, Entertainment, and Venue.


  The Open Call Portal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Open Call Portal''s developer surface includes API reference, engineering blog, and 17 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Open Call Portal API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: opencallportal-com-rules
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 16.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.51
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 13.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Open Call Portal Domain Security
  slug: opencallportal-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opencallportal-com
tags:
- Company
- Event
- Talent Marketplace
- Entertainment
- Venue
website: https://opencallportal.com/
---
