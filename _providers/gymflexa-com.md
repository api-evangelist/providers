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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GymFlexa API providing gym management endpoints.
  name: GymFlexa API
  slug: gymflexa-api
- baseURL: https://api.gymflexa.com
  baseurl_source: declared
  description: 'GymFlexa API API: 28 operations.'
  name: GymFlexa API API
  slug: gymflexa-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/gymflexa-com/rules/gymflexa-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gymflexa-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gymflexa-com/json-ld/gymflexa-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gymflexa-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gymflexa-com/vocabulary/gymflexa-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gymflexa-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gymflexa-com/conformance/gymflexa-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gymflexa-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/gymflexa-com/data-model/gymflexa-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gymflexa-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/gymflexa-com/cli/gymflexa-com-cli.yml
  title: ''
  type: CLI
  url: cli/gymflexa-com-cli.yml
- group: design
  href: https://artifacts.apis.io/gymflexa-com/errors/gymflexa-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gymflexa-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/gymflexa-com/llms/gymflexa-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gymflexa-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gymflexa-com/well-known/gymflexa-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gymflexa-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gymflexa-com/hosts/gymflexa-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gymflexa-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gymflexa-com/vendors/gymflexa-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gymflexa-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.gymflexa.com/status
- group: auth
  href: https://artifacts.apis.io/gymflexa-com/security/gymflexa-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gymflexa-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gymflexa.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.gymflexa.com/docs/en/
- group: company
  title: ''
  type: Blog
  url: https://www.gymflexa.com/blog/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gymflexa.com/en/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gymflexa.com/en/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gymflexa.com/en/terms-and-conditions/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.gymflexa.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://www.gymflexa.com/api/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gymflexa.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gymflexa.com/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.gymflexa.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.gymflexa.com/.well-known/skills/index.json
created: '2026-11-10'
description: GymFlexa provides modern gym management software that streamlines memberships, class schedules, and payments for fitness centers. The platform offers tools for automated class booking, attendance tracking, and administrative task reduction, helping gyms operate more efficiently and improve member experience.
json_schemas:
- name: Appointment
  property_count: 10
  slug: gymflexa-com-appointment
- name: Gym
  property_count: 10
  slug: gymflexa-com-gym
- name: Member
  property_count: 9
  slug: gymflexa-com-member
- name: Payment
  property_count: 9
  slug: gymflexa-com-payment
- name: Service
  property_count: 9
  slug: gymflexa-com-service
- name: WebhookSubscription
  property_count: 8
  slug: gymflexa-com-webhook-subscription
jsonld:
- class_count: 8
  name: Gymflexa Com Context
  property_count: 34
  slug: gymflexa-com-context
layout: provider
modified: '2026-11-10'
name: GymFlexa
nav: Providers
network: true
overview: 'GymFlexa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Fitness, Software-as-a-Service, Gym Management, Membership, and Scheduling.


  The GymFlexa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GymFlexa''s developer surface includes CLI, documentation, engineering blog, pricing, API reference, and 20 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: GymFlexa API Rules
  rule_count: 48
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 2
  slug: gymflexa-com-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.75
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 43.5
    discoverability: 80.4
    operational_transparency: 14.3
  previous_composite: 40.8
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gymflexa-com/gymflexa-com-2026-12-08T213643.png
security:
- kind: domain-security
  name: GymFlexa Domain Security
  slug: gymflexa-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gymflexa-com
tags:
- Fitness
- Software-as-a-Service
- Gym Management
- Membership
- Scheduling
website: https://www.gymflexa.com/
---
