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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API providing stargazing forecasts, aurora predictions, dark‑site listings, and alert management.
  name: Stellarhound API
  slug: stellarhound-api
- description: 'Stellarhound Api API: 15 operations.'
  name: Stellarhound Api API
  slug: stellarhound-api-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/stellarhound-com/rules/stellarhound-com-rules.yml
  title: ''
  type: Spectral
  url: rules/stellarhound-com-rules.yml
- group: design
  href: https://artifacts.apis.io/stellarhound-com/json-ld/stellarhound-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stellarhound-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/stellarhound-com/vocabulary/stellarhound-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stellarhound-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stellarhound-com/data-model/stellarhound-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stellarhound-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/stellarhound-com/errors/stellarhound-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stellarhound-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stellarhound-com/conformance/stellarhound-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stellarhound-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stellarhound-com/llms/stellarhound-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stellarhound-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/stellarhound-com/mcp/stellarhound-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stellarhound-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/stellarhound-com/hosts/stellarhound-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stellarhound-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stellarhound-com/vendors/stellarhound-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stellarhound-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://stellarhound.com/guides
- group: auth
  href: https://artifacts.apis.io/stellarhound-com/security/stellarhound-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stellarhound-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stellarhound.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stellarhound.com/privacy
created: '2026-11-26'
description: Stellarhound provides a stargazing forecast and dark‑sky site finder. It aggregates cloud, moon, and light‑pollution data to score nightly sky conditions, helping users discover optimal locations for astronomical observation. The service emphasizes privacy, processing all location data locally in the browser and never storing queries on its servers.
image: https://stellarhound.com/_og/s/c_EventCard,title_Know+your+night+sky+before+you+drive,kicker_Stargazing+forecasts,date_~Q2xvdWQgwrcgTW9vbiDCtyBMaWdodCBwb2xsdXRpb24g4oCUIGFueSBsb2NhdGlvbiBvbiBFYXJ0aA,glyph_star.png
json_schemas:
- name: SubscribeBody
  property_count: 3
  slug: stellarhound-com-subscribe-body
jsonld:
- class_count: 3
  name: Stellarhound Com Context
  property_count: 9
  slug: stellarhound-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at stellarhound.com.
  name: Stellarhound MCP Server
  slug: stellarhound-com-mcp-yml
modified: '2026-11-26'
name: Stellarhound
nav: Providers
network: true
overview: 'Stellarhound publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Api API, and 1 more. Tagged areas include Astronomy, Weather, DarkSky, Open Source, and Privacy.


  The Stellarhound catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stellarhound''s developer surface includes documentation and 13 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Stellarhound API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: stellarhound-com-rules
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.91
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 46.4
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Stellarhound Domain Security
  slug: stellarhound-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stellarhound-com
tags:
- Astronomy
- Weather
- DarkSky
- Open Source
- Privacy
website: https://stellarhound.com/
---
