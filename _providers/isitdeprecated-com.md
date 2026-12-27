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
    agentic_access: derived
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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 21.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Is It Deprecated Agentic Access
  operation_count: 9
  slug: isitdeprecated-com-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- description: The Calendar API from Is It Deprecated — 1 operation(s) for calendar.
  name: Is It Deprecated Calendar API
  slug: isitdeprecated-com-calendar-api
- description: The Events API from Is It Deprecated — 1 operation(s) for events.
  name: Is It Deprecated Events API
  slug: isitdeprecated-com-events-api
- description: The Healthz API from Is It Deprecated — 1 operation(s) for healthz.
  name: Is It Deprecated Healthz API
  slug: isitdeprecated-com-healthz-api
- description: The Mcp API from Is It Deprecated — 1 operation(s) for mcp.
  name: Is It Deprecated MCP API
  slug: isitdeprecated-com-mcp-api
- description: The Models API from Is It Deprecated — 1 operation(s) for models.
  name: Is It Deprecated Models API
  slug: isitdeprecated-com-models-api
- description: The Stats API from Is It Deprecated — 1 operation(s) for stats.
  name: Is It Deprecated Stats API
  slug: isitdeprecated-com-stats-api
- description: The Webhooks API from Is It Deprecated — 2 operation(s) for webhooks.
  name: Is It Deprecated Webhooks API
  slug: isitdeprecated-com-webhooks-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/isitdeprecated-com/capabilities/isitdeprecated-com-capability-edges.yml
  title: Is It Deprecated Business Capability Map
  type: CapabilityMap
  url: capabilities/isitdeprecated-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/isitdeprecated-com/agentic-access/isitdeprecated-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/isitdeprecated-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/isitdeprecated-com/rules/isitdeprecated-com-rules.yml
  title: ''
  type: Spectral
  url: rules/isitdeprecated-com-rules.yml
- group: design
  href: https://artifacts.apis.io/isitdeprecated-com/json-ld/isitdeprecated-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/isitdeprecated-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/isitdeprecated-com/vocabulary/isitdeprecated-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/isitdeprecated-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/isitdeprecated-com/data-model/isitdeprecated-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/isitdeprecated-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/isitdeprecated-com/errors/isitdeprecated-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/isitdeprecated-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/isitdeprecated-com/conformance/isitdeprecated-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/isitdeprecated-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/isitdeprecated-com/hosts/isitdeprecated-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/isitdeprecated-com-hosts.yml
- group: docs
  title: ''
  type: APIReference
  url: https://isitdeprecated.com/v1/docs
- group: auth
  href: https://artifacts.apis.io/isitdeprecated-com/security/isitdeprecated-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/isitdeprecated-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://isitdeprecated.com/
created: '2026-11-12'
description: 'isitdeprecated-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: WebhookIn
  property_count: 2
  slug: isitdeprecated-com-webhook-in
jsonld:
- class_count: 3
  name: Isitdeprecated Com Context
  property_count: 6
  slug: isitdeprecated-com-context
layout: provider
modified: '2026-11-12'
name: Is It Deprecated
nav: Providers
network: true
overview: 'Is It Deprecated publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Calendar API, Events API, Healthz API, and 4 more. Tagged areas include AI Models, Price Changes, Capacity Limits, and Provider Changes.


  The Is It Deprecated catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Is It Deprecated''s developer surface includes API reference and 11 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Is It Deprecated API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: isitdeprecated-com-rules
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.99
      facet: regulatory
      mean: 17.9
      score: 4.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 18.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.06
  coverage:
    artifact_dirs: 18
    catalog_earned: 36.2
    catalog_earned_first_party: 0.0
    catalog_gap: 78.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 44.6
    developer_ergonomics: 7.0
    discoverability: 35.7
    operational_transparency: 0.0
  previous_composite: 16.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/isitdeprecated-com/isitdeprecated-com-2026-12-08T221341.png
security:
- kind: domain-security
  name: Is It Deprecated Domain Security
  slug: isitdeprecated-com-domain-security
  summary_line: TLSv1.3
slug: isitdeprecated-com
tags:
- AI Models
- Price Changes
- Capacity Limits
- Provider Changes
website: https://isitdeprecated.com/
---
