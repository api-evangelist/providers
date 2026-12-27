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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: tierlistmaps Agentic Access
  operation_count: 12
  slug: tierlistmaps-com-agentic-access
  summary_line: 12 operations · 9 acting
api_count: 1
apis:
- baseURL: https://tierlistmaps.com
  baseurl_source: declared
  description: The Items API from tierlistmaps, for items.
  name: tierlistmaps Items API
  slug: tierlistmaps-com-items-api
- baseURL: https://tierlistmaps.com
  baseurl_source: declared
  description: The Maps API from tierlistmaps, for maps.
  name: tierlistmaps Maps API
  slug: tierlistmaps-com-maps-api
- baseURL: https://tierlistmaps.com
  baseurl_source: declared
  description: The Presets API from tierlistmaps, for presets.
  name: tierlistmaps Presets API
  slug: tierlistmaps-com-presets-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/tierlistmaps-com/agentic-access/tierlistmaps-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tierlistmaps-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tierlistmaps-com/rules/tierlistmaps-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tierlistmaps-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tierlistmaps-com/json-ld/tierlistmaps-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tierlistmaps-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tierlistmaps-com/vocabulary/tierlistmaps-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tierlistmaps-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tierlistmaps-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tierlistmaps-com/data-model/tierlistmaps-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tierlistmaps-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tierlistmaps-com/errors/tierlistmaps-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tierlistmaps-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tierlistmaps-com/conformance/tierlistmaps-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tierlistmaps-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tierlistmaps-com/llms/tierlistmaps-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tierlistmaps-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tierlistmaps-com/hosts/tierlistmaps-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tierlistmaps-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tierlistmaps-com/vendors/tierlistmaps-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tierlistmaps-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://tierlistmaps.com/media
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/walidboulanouar/tierlistmaps/releases/latest
- group: company
  title: ''
  type: Blog
  url: https://tierlistmaps.com/blog
- group: auth
  href: https://artifacts.apis.io/tierlistmaps-com/authentication/tierlistmaps-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tierlistmaps-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tierlistmaps-com/security/tierlistmaps-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tierlistmaps-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tierlistmaps.com
- group: docs
  title: ''
  type: Documentation
  url: https://tierlistmaps.com/developers
created: '2026-12-08'
description: Tierlistmaps provides a free, no‑key REST API that lets developers create and manage tier lists, 2x2 alignment charts, world maps, Venn diagrams, bingo cards and other visual ranking tools. The service offers endpoints for listing presets, creating maps with an edit token, updating items, uploading images, and retrieving map data. Rate limits are 300 calls per hour per IP address with a maximum of 20 new maps per hour. All operations are documented in an OpenAPI 3.1 specification and can be used without authentication, making it easy to integrate into AI agents or web applications.
image: https://tierlistmaps.com/og.png
jsonld:
- class_count: 1
  name: Tierlistmaps Com Context
  property_count: 1
  slug: tierlistmaps-com-context
layout: provider
modified: '2026-12-08'
name: tierlistmaps
nav: Providers
network: true
overview: 'tierlistmaps publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Items API, Maps API, and Presets API. Tagged areas include Company, Free, Tier Lists, and Maps.


  The tierlistmaps catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  tierlistmaps'' developer surface includes changelog, engineering blog, authentication, documentation, and 14 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: tierlistmaps API Rules
  rule_count: 59
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 5
  slug: tierlistmaps-com-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.08
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 57.0
    developer_ergonomics: 25.0
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 29.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: tierlistmaps Authentication
  slug: tierlistmaps-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: tierlistmaps Domain Security
  slug: tierlistmaps-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: tierlistmaps-com-manage-items
  slug: tierlistmaps-com-manage-items
  url: https://artifacts.apis.io/tierlistmaps-com/skills/tierlistmaps-com-manage-items.md
slug: tierlistmaps-com
tags:
- Company
- Free
- Tier Lists
- Maps
website: https://tierlistmaps.com
---
