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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 16.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public read‑only JSON API listing multiplayer game servers across various platforms.
  name: ServerRoam API
  slug: serverroam-api
- baseURL: https://serverroam.com
  baseurl_source: declared
  description: ServerRoam API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider's own document.
  name: ServerRoam API
  slug: serverroam-com-api
artifact_total: 12
asyncapis:
- description: ''
  name: Serverroam Com Webhooks
  slug: serverroam-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/serverroam-com/capabilities/serverroam-com-capability-edges.yml
  title: ServerRoam Business Capability Map
  type: CapabilityMap
  url: capabilities/serverroam-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/serverroam-com/rules/serverroam-com-rules.yml
  title: ''
  type: Spectral
  url: rules/serverroam-com-rules.yml
- group: design
  href: https://artifacts.apis.io/serverroam-com/json-ld/serverroam-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/serverroam-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/serverroam-com/vocabulary/serverroam-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/serverroam-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/serverroam-com/asyncapi/serverroam-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/serverroam-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/serverroam-com/data-model/serverroam-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/serverroam-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/serverroam-com/conformance/serverroam-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/serverroam-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/serverroam-com/llms/serverroam-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/serverroam-com-llms.txt
- group: other
  href: https://artifacts.apis.io/serverroam-com/hosts/serverroam-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/serverroam-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/serverroam-com/vendors/serverroam-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/serverroam-com-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://serverroam.com/redm/tags/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://serverroam.com/privacy
- group: start
  title: ''
  type: Login
  url: https://serverroam.com/sign-in
- group: start
  title: ''
  type: DeveloperPortal
  url: https://serverroam.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://serverroam.com/developers/votifier
- group: auth
  href: https://artifacts.apis.io/serverroam-com/security/serverroam-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serverroam-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://serverroam.com
- group: docs
  title: ''
  type: Documentation
  url: https://serverroam.com/developers/api
coverage:
  checked: '2026-12-09'
  detail: ServerRoam provides a public read‑only JSON API but no machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://serverroam.com/api/v1/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-09'
description: ServerRoam provides a public, keyless, read‑only JSON API that lists multiplayer game servers across Minecraft, FiveM, RedM, Rust, Garry’s Mod, DayZ and Discord. The service aggregates live player counts, votes and server details from public server lists such as Cfx.re, Steam, open.mp and DDNet, and makes them available via https://serverroam.com/api/v1. It is an independent project offering free listings for server owners and a voting system for players, with optional webhooks for vote notifications.
image: https://serverroam.com/og/site.png?lang=en
json_schemas:
- name: GetApiV1ServersMinecraftExampleSmpResponse
  property_count: 2
  slug: serverroam-com-get-api-v1-servers-minecraft-example-smp-response
- name: GetServersGameSlugResponse
  property_count: 2
  slug: serverroam-com-get-servers-game-slug-response
- name: GetServersResponse
  property_count: 3
  slug: serverroam-com-get-servers-response
- name: PostApiV1ServersCompareRequest
  property_count: 4
  slug: serverroam-com-post-api-v1-servers-compare-request
- name: PostApiV1ServersRequest
  property_count: 4
  slug: serverroam-com-post-api-v1-servers-request
- name: PostApiV1ServersResponse
  property_count: 3
  slug: serverroam-com-post-api-v1-servers-response
jsonld:
- class_count: 9
  name: Serverroam Com Context
  property_count: 8
  slug: serverroam-com-context
layout: provider
modified: '2026-12-09'
name: ServerRoam
nav: Providers
network: true
overview: 'ServerRoam is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Multiplayer, and Server List.


  The ServerRoam catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ServerRoam''s developer surface includes sandbox, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: ServerRoam API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: serverroam-com-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 29.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.33
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 31.0
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 28.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ServerRoam Domain Security
  slug: serverroam-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: serverroam-com
tags:
- Company
- Gaming
- Multiplayer
- Server List
website: https://serverroam.com
---
