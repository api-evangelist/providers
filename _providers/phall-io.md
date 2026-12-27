---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Leonida Atlas Agentic Access
  operation_count: 20
  slug: phall-io-agentic-access
  summary_line: 20 operations · 2 acting
api_count: 2
apis:
- description: Remote MCP server over Streamable HTTP with no authentication, exposing the same read-only operations as MCP tools (entity search, place search, nearby, routing, player-state planning). Supports MCP p
  name: Leonida Atlas MCP Server
  slug: leonida-atlas-mcp-server
- baseURL: https://gta.phall.io
  baseurl_source: declared
  description: The atlas API from Leonida Atlas, for atlas.
  name: Leonida Atlas Atlas API
  slug: phall-io-atlas-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/phall-io/agentic-access/phall-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/phall-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/phall-io/rules/phall-io-rules.yml
  title: ''
  type: Spectral
  url: rules/phall-io-rules.yml
- group: design
  href: https://artifacts.apis.io/phall-io/json-ld/phall-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/phall-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/phall-io/vocabulary/phall-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/phall-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/phall-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/phall-io/data-model/phall-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/phall-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/phall-io/conventions/phall-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/phall-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/phall-io/authentication/phall-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/phall-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/phall-io/lifecycle/phall-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/phall-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/phall-io/errors/phall-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/phall-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/phall-io/conformance/phall-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/phall-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/phall-io/overlays/phall-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/phall-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/phall-io/llms/phall-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phall-io-llms.txt
- group: other
  href: https://artifacts.apis.io/phall-io/a2a/phall-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/phall-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/phall-io/mcp/phall-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/phall-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/phall-io/well-known/phall-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phall-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/phall-io/hosts/phall-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/phall-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/phall-io/vendors/phall-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/phall-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/phall-io/security/phall-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phall-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gta.phall.io/
- group: docs
  title: ''
  type: Documentation
  url: https://gta.phall.io/about
- group: docs
  title: ''
  type: APIReference
  url: https://gta.phall.io/api/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/phall1
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/phall1/leonida-atlas
- group: start
  title: ''
  type: GettingStarted
  url: https://gta.phall.io/llms.txt
created: '2026-12-25'
description: Leonida Atlas is an open, read-only data service for Grand Theft Auto VI's state of Leonida, built by independent developer Patrick Hall (phall.io) and served at gta.phall.io. It maps every known place in Leonida (collectibles, stunts, robberies, shops, vehicle spawns, wildlife, landmarks) and adds a knowledge layer of vehicles, robbery targets, missions, chapters, properties and characters, where each fact carries its source and a verification status and missing facts are reported as unknown rather than guessed. The same data is exposed as a public HTTP API with an OpenAPI 3.1 document, a no-auth Streamable HTTP MCP server, an A2A agent card, llms.txt and bulk JSON/NDJSON/GeoJSON downloads; the code is MIT-licensed on GitHub.
image: https://phall.io/og.png
jsonld:
- class_count: 4
  name: Phall Io Context
  property_count: 4
  slug: phall-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at gta.phall.io over streamable HTTP; 17 tools listed.
  name: Leonida Atlas MCP Server
  slug: leonida-atlas
modified: '2026-12-25'
name: Leonida Atlas
nav: Providers
network: true
overview: 'Leonida Atlas publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network, including Atlas API, and 1 more. Tagged areas include Gaming, Video Games, Maps, Open Data, and MCP.


  The Leonida Atlas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Leonida Atlas'' developer surface includes authentication, documentation, API reference, getting-started guide, and 21 more developer resources.'
plans:
- name: Leonida Atlas Plans Pricing
  plan_count: 0
  slug: phall-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Leonida Atlas Rate Limits
  slug: phall-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Leonida Atlas API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: phall-io-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 13.3
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.17
  coverage:
    artifact_dirs: 25
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 52.6
    developer_ergonomics: 41.3
    discoverability: 85.0
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Leonida Atlas Authentication
  slug: phall-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Leonida Atlas Domain Security
  slug: phall-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: find-and-route-to-places
  slug: phall-io-find-and-route-to-places
  url: https://artifacts.apis.io/phall-io/skills/phall-io-find-and-route-to-places.md
- name: plan-a-chapter
  slug: phall-io-plan-a-chapter
  url: https://artifacts.apis.io/phall-io/skills/phall-io-plan-a-chapter.md
slug: phall-io
tags:
- Gaming
- Video Games
- Maps
- Open Data
- MCP
- Agent-Native
- Geospatial
- Read Only
website: https://gta.phall.io/
---
