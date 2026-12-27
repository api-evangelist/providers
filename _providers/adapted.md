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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Adapted Agentic Access
  operation_count: 44
  slug: adapted-agentic-access
  summary_line: 44 operations · 27 acting
api_count: 1
apis:
- baseURL: https://api.adapted.app
  baseurl_source: declared
  description: The Adapted API API from Adapted, for adapted api.
  name: Adapted Adapted API
  slug: adapted-adapted-api-api
- baseURL: https://api.adapted.app
  baseurl_source: declared
  description: The Chat API from Adapted, for chat.
  name: Adapted Chat API
  slug: adapted-chat-api
- baseURL: https://api.adapted.app
  baseurl_source: declared
  description: The Concierge API from Adapted, for concierge.
  name: Adapted Concierge API
  slug: adapted-concierge-api
- baseURL: https://api.adapted.app
  baseurl_source: declared
  description: The exercises API from Adapted, for exercises.
  name: Adapted Exercises API
  slug: adapted-exercises-api
- baseURL: https://api.adapted.app
  baseurl_source: declared
  description: The Health API from Adapted, for health.
  name: Adapted Health API
  slug: adapted-health-api
- baseURL: https://api.adapted.app
  baseurl_source: declared
  description: The Integrations API from Adapted, for integrations.
  name: Adapted Integrations API
  slug: adapted-integrations-api
- baseURL: https://api.adapted.app
  baseurl_source: declared
  description: The Jobs API from Adapted, for jobs.
  name: Adapted Jobs API
  slug: adapted-jobs-api
- baseURL: https://api.adapted.app
  baseurl_source: declared
  description: The Profiles API from Adapted, for profiles.
  name: Adapted Profiles API
  slug: adapted-profiles-api
- baseURL: https://api.adapted.app
  baseurl_source: declared
  description: The Programs API from Adapted, for programs.
  name: Adapted Programs API
  slug: adapted-programs-api
- baseURL: https://api.adapted.app
  baseurl_source: declared
  description: The Sessions API from Adapted, for sessions.
  name: Adapted Sessions API
  slug: adapted-sessions-api
- baseURL: https://api.adapted.app
  baseurl_source: declared
  description: The Webhooks API from Adapted, for webhooks.
  name: Adapted Webhooks API
  slug: adapted-webhooks-api
- baseURL: https://api.adapted.app
  baseurl_source: declared
  description: The Check Ins API from Adapted, for check ins.
  name: Adapted Check Ins API
  slug: adapted-check-ins-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/adapted/capabilities/adapted-capability-edges.yml
  title: Adapted Business Capability Map
  type: CapabilityMap
  url: capabilities/adapted-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/adapted/agentic-access/adapted-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adapted-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/adapted/rules/adapted-rules.yml
  title: ''
  type: Spectral
  url: rules/adapted-rules.yml
- group: design
  href: https://artifacts.apis.io/adapted/json-ld/adapted-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adapted-context.jsonld
- group: design
  href: https://artifacts.apis.io/adapted/vocabulary/adapted-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adapted-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/adapted/data-model/adapted-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adapted-data-model.yml
- group: design
  href: https://artifacts.apis.io/adapted/errors/adapted-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adapted-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adapted/conformance/adapted-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adapted-conformance.yml
- group: agent
  href: https://artifacts.apis.io/adapted/llms/adapted-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adapted-llms.txt
- group: other
  href: https://artifacts.apis.io/adapted/hosts/adapted-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adapted-hosts.yml
- group: other
  href: https://artifacts.apis.io/adapted/vendors/adapted-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adapted-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://adapted.app/blog
- group: auth
  href: https://artifacts.apis.io/adapted/security/adapted-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adapted-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adapted.app
created: '2026-12-06'
description: Adapted builds personalized prehab and mobility programs for athletes. The platform creates customized injury‑prevention and recovery plans based on sport, injury history, and training goals, leveraging data‑driven insights to improve performance and reduce downtime. It offers a suite of APIs for program creation, progress tracking, and analytics, enabling integration with health apps and wearables.
json_schemas:
- name: ProfileResponse
  property_count: 11
  slug: adapted-profile-response
- name: ProfileUpdate
  property_count: 9
  slug: adapted-profile-update
- name: ProgramPlan
  property_count: 5
  slug: adapted-program-plan
- name: ProgramResponse
  property_count: 16
  slug: adapted-program-response
- name: ProgramUpdate
  property_count: 12
  slug: adapted-program-update
- name: SessionResponse
  property_count: 14
  slug: adapted-session-response
jsonld:
- class_count: 51
  name: Adapted Context
  property_count: 112
  slug: adapted-context
layout: provider
modified: '2026-12-06'
name: Adapted
nav: Providers
network: true
overview: 'Adapted publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Adapted API, Chat API, Concierge API, and 9 more. Tagged areas include Company, Health, Fitness, Mobility, and Prehab.


  The Adapted catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Adapted''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Adapted API Rules
  rule_count: 36
  severity_counts:
    error: 29
    hint: 0
    info: 2
    warn: 5
  slug: adapted-rules
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 12.1
      score: 5.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.79
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 53.7
    developer_ergonomics: 2.3
    discoverability: 69.6
    operational_transparency: 0.0
  previous_composite: 21.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adapted/adapted-2026-12-08T091000.png
security:
- kind: domain-security
  name: Adapted Domain Security
  slug: adapted-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adapted
tags:
- Company
- Health
- Fitness
- Mobility
- Prehab
website: https://adapted.app
---
