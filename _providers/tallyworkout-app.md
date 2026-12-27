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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Tally Workout, a mobile fitness app offering AI‑assisted workout planning and tracking. Documentation is available at the guides page.
  name: Tally Workout API
  slug: tally-workout-api
- baseURL: https://mcp.tallyworkout.app
  baseurl_source: declared
  description: Tally Workout API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Tally Workout API
  slug: tallyworkout-app-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/tallyworkout-app/rules/tallyworkout-app-rules.yml
  title: ''
  type: Spectral
  url: rules/tallyworkout-app-rules.yml
- group: design
  href: https://artifacts.apis.io/tallyworkout-app/json-ld/tallyworkout-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tallyworkout-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/tallyworkout-app/vocabulary/tallyworkout-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tallyworkout-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tallyworkout-app/data-model/tallyworkout-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tallyworkout-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/tallyworkout-app/authentication/tallyworkout-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tallyworkout-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/tallyworkout-app/conformance/tallyworkout-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tallyworkout-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tallyworkout-app/llms/tallyworkout-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tallyworkout-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/tallyworkout-app/well-known/tallyworkout-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tallyworkout-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/tallyworkout-app/hosts/tallyworkout-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tallyworkout-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/tallyworkout-app/vendors/tallyworkout-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tallyworkout-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tallyworkout-app/security/tallyworkout-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tallyworkout-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tallyworkout.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tallyworkout.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tallyworkout.app/terms
- group: docs
  title: ''
  type: Documentation
  url: https://tallyworkout.app/guides
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are public HTML but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://tallyworkout.app/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Tally Workout is a mobile fitness app that logs your weight‑lifting sets and uses AI agents such as Claude, Codex, Hark, Muse, and others to plan future workouts. Users can connect their preferred AI, receive personalized program adjustments, and track progress across iPhone and Android devices. The service offers multiple workout programs, integrates with AI agents via API keys, and provides privacy‑focused terms and policies.
image: https://tallyworkout.app/og-v2.png
json_schemas:
- name: PostApiOauthRegisterRequest
  property_count: 2
  slug: tallyworkout-app-post-api-oauth-register-request
jsonld:
- class_count: 1
  name: Tallyworkout App Context
  property_count: 2
  slug: tallyworkout-app-context
layout: provider
modified: '2026-11-26'
name: Tally Workout
nav: Providers
network: true
overview: 'Tally Workout is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fitness, Artificial Intelligence, Mobile, and Workouts.


  The Tally Workout catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tally Workout''s developer surface includes authentication, documentation, and 13 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Tally Workout API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: tallyworkout-app-rules
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    base: 22.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.68
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 22.3
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 22.7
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tally Workout Authentication
  slug: tallyworkout-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tally Workout Domain Security
  slug: tallyworkout-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tallyworkout-app
tags:
- Company
- Fitness
- Artificial Intelligence
- Mobile
- Workouts
- Health
website: https://tallyworkout.app/
---
