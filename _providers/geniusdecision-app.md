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
    dynamic_client_registration: documented
    error_semantics: derived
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: Genius Decision App Agentic Access
  operation_count: 22
  slug: geniusdecision-app-agentic-access
  summary_line: 22 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: /
  baseurl_source: spec
  description: The Agents API from Genius Decision App — 5 operation(s) for agents.
  name: Genius Decision App Agents API
  slug: geniusdecision-app-agents-api
- baseURL: /
  baseurl_source: spec
  description: The Cases API from Genius Decision App — 3 operation(s) for cases.
  name: Genius Decision App Cases API
  slug: geniusdecision-app-cases-api
- baseURL: /
  baseurl_source: spec
  description: The Choice API from Genius Decision App — 1 operation(s) for choice.
  name: Genius Decision App Choice API
  slug: geniusdecision-app-choice-api
- baseURL: /
  baseurl_source: spec
  description: The Config API from Genius Decision App — 1 operation(s) for config.
  name: Genius Decision App Config API
  slug: geniusdecision-app-config-api
- baseURL: /
  baseurl_source: spec
  description: The Examples API from Genius Decision App — 1 operation(s) for examples.
  name: Genius Decision App Examples API
  slug: geniusdecision-app-examples-api
- baseURL: /
  baseurl_source: spec
  description: The Health API from Genius Decision App — 1 operation(s) for health.
  name: Genius Decision App Health API
  slug: geniusdecision-app-health-api
- baseURL: /
  baseurl_source: spec
  description: The Jobs API from Genius Decision App — 3 operation(s) for jobs.
  name: Genius Decision App Jobs API
  slug: geniusdecision-app-jobs-api
- baseURL: /
  baseurl_source: spec
  description: The Me API from Genius Decision App — 1 operation(s) for me.
  name: Genius Decision App Me API
  slug: geniusdecision-app-me-api
- baseURL: /
  baseurl_source: spec
  description: The Missions API from Genius Decision App — 1 operation(s) for missions.
  name: Genius Decision App Missions API
  slug: geniusdecision-app-missions-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/geniusdecision-app/capabilities/geniusdecision-app-capability-edges.yml
  title: Genius Decision App Business Capability Map
  type: CapabilityMap
  url: capabilities/geniusdecision-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/geniusdecision-app/agentic-access/geniusdecision-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/geniusdecision-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/geniusdecision-app/rules/geniusdecision-app-rules.yml
  title: ''
  type: Spectral
  url: rules/geniusdecision-app-rules.yml
- group: design
  href: https://artifacts.apis.io/geniusdecision-app/json-ld/geniusdecision-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/geniusdecision-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/geniusdecision-app/vocabulary/geniusdecision-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/geniusdecision-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/geniusdecision-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/geniusdecision-app/data-model/geniusdecision-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/geniusdecision-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/geniusdecision-app/errors/geniusdecision-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/geniusdecision-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/geniusdecision-app/conformance/geniusdecision-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/geniusdecision-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/geniusdecision-app/llms/geniusdecision-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geniusdecision-app-llms.txt
- group: other
  href: https://artifacts.apis.io/geniusdecision-app/hosts/geniusdecision-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geniusdecision-app-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geniusdecision.app/static/privacy.html
- group: auth
  href: https://artifacts.apis.io/geniusdecision-app/authentication/geniusdecision-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/geniusdecision-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/geniusdecision-app/security/geniusdecision-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geniusdecision-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geniusdecision.app/
created: '2026-11-09'
description: Genius Decision App provides a platform that calculates which decisions sustain life and wellbeing across scenarios, aiming to keep the nine planetary boundaries safe. The service offers AI‑driven decision‑making tools for individuals, organizations, and policymakers to evaluate impacts on health, environment, and society. By integrating data from planetary health metrics, the platform helps users align actions with sustainability goals and track progress toward a thriving future for all.
json_schemas:
- name: AgentRegistration
  property_count: 3
  slug: geniusdecision-app-agent-registration
- name: CaseDetails
  property_count: 4
  slug: geniusdecision-app-case-details
- name: ChoiceModel
  property_count: 4
  slug: geniusdecision-app-choice-model
- name: CreateCase
  property_count: 0
  slug: geniusdecision-app-create-case
- name: FdqInput
  property_count: 7
  slug: geniusdecision-app-fdq-input
- name: HoursInput
  property_count: 5
  slug: geniusdecision-app-hours-input
- name: JobEnvelope
  property_count: 1
  slug: geniusdecision-app-job-envelope
jsonld:
- class_count: 14
  name: Geniusdecision App Context
  property_count: 46
  slug: geniusdecision-app-context
layout: provider
modified: '2026-11-09'
name: Genius Decision App
nav: Providers
network: true
overview: 'Genius Decision App publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agents API, Cases API, Choice API, and 6 more. Tagged areas include Company, Artificial Intelligence, Decision-Making, Sustainability, and Platform.


  The Genius Decision App catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Genius Decision App''s developer surface includes authentication and 14 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Genius Decision App API Rules
  rule_count: 44
  severity_counts:
    error: 36
    hint: 0
    info: 4
    warn: 4
  slug: geniusdecision-app-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.29
  coverage:
    artifact_dirs: 22
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 64.3
    developer_ergonomics: 13.4
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/geniusdecision-app/geniusdecision-app-2026-12-08T211651.png
security:
- kind: authentication
  name: Genius Decision App Authentication
  slug: geniusdecision-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Genius Decision App Domain Security
  slug: geniusdecision-app-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: geniusdecision-app-create-and-run-case
  slug: geniusdecision-app-create-and-run-case
  url: https://artifacts.apis.io/geniusdecision-app/skills/geniusdecision-app-create-and-run-case.md
slug: geniusdecision-app
tags:
- Company
- Artificial Intelligence
- Decision-Making
- Sustainability
- Platform
website: https://geniusdecision.app/
---
