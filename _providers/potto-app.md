---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 2
  name: Potto Agentic Access
  operation_count: 15
  slug: potto-app-agentic-access
  summary_line: 15 operations · 5 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://potto.app
  baseurl_source: declared
  description: The Journeys API from Potto — 1 operation(s) for journeys.
  name: Potto Journeys API
  slug: potto-app-journeys-api
- baseURL: https://potto.app
  baseurl_source: declared
  description: The Learnables API from Potto — 3 operation(s) for learnables.
  name: Potto Learnables API
  slug: potto-app-learnables-api
- baseURL: https://potto.app
  baseurl_source: declared
  description: The Learning API from Potto — 8 operation(s) for learning.
  name: Potto Learning API
  slug: potto-app-learning-api
- baseURL: https://potto.app
  baseurl_source: declared
  description: The Lessons API from Potto — 1 operation(s) for lessons.
  name: Potto Lessons API
  slug: potto-app-lessons-api
- baseURL: https://potto.app
  baseurl_source: declared
  description: The Potto Japan Agent API API from Potto — 1 operation(s) for potto japan agent api.
  name: Potto Potto Japan Agent API
  slug: potto-app-potto-japan-agent-api-api
- baseURL: https://potto.app
  baseurl_source: declared
  description: The Worlds API from Potto — 1 operation(s) for worlds.
  name: Potto Worlds API
  slug: potto-app-worlds-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/potto-app/capabilities/potto-app-capability-edges.yml
  title: Potto Business Capability Map
  type: CapabilityMap
  url: capabilities/potto-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/potto-app/agentic-access/potto-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/potto-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/potto-app/plans/potto-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/potto-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/potto-app/rules/potto-app-rules.yml
  title: ''
  type: Spectral
  url: rules/potto-app-rules.yml
- group: design
  href: https://artifacts.apis.io/potto-app/json-ld/potto-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/potto-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/potto-app/vocabulary/potto-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/potto-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/potto-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/potto-app/data-model/potto-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/potto-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/potto-app/authentication/potto-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/potto-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/potto-app/errors/potto-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/potto-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/potto-app/conformance/potto-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/potto-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/potto-app/llms/potto-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/potto-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/potto-app/well-known/potto-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/potto-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/potto-app/hosts/potto-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/potto-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/potto-app/vendors/potto-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/potto-app-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://potto.app/developers/
- group: auth
  href: https://artifacts.apis.io/potto-app/scopes/potto-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/potto-app-scopes.yml
- group: auth
  href: https://artifacts.apis.io/potto-app/security/potto-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/potto-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://potto.app/
- group: docs
  title: ''
  type: Documentation
  url: https://potto.app/docs
- group: company
  title: ''
  type: Blog
  url: https://potto.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://potto.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://potto.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://potto.app/privacy
created: '2026-11-21'
description: Potto is a language learning platform focused on practical Japanese for real-life situations in Japan. It offers small, context‑specific apps that teach counters, forms, and cultural nuances, providing human support for living, working, and settling in Japan. The service emphasizes real‑world usage over textbook learning, with no required account or download for many features.
image: https://potto.app/og-image.png
json_schemas:
- name: Billing
  property_count: 6
  slug: potto-app-billing
- name: LearnableSummary
  property_count: 11
  slug: potto-app-learnable-summary
jsonld:
- class_count: 3
  name: Potto App Context
  property_count: 19
  slug: potto-app-context
layout: provider
modified: '2026-11-21'
name: Potto
nav: Providers
network: true
overview: 'Potto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Journeys API, Learnables API, Learning API, and 3 more. Tagged areas include Language Learning, Japanese, Education, Mobile App, and Culture.


  The Potto catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Potto''s developer surface includes authentication, API reference, documentation, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: Potto Plans Pricing
  plan_count: 3
  slug: potto-app-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Potto API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: potto-app-rules
scopes:
- name: Potto Scopes
  scope_count: 2
  slug: potto-app-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.5
      facet: regulatory
      mean: 18.4
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.48
  coverage:
    artifact_dirs: 24
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 66.6
    developer_ergonomics: 24.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Potto Authentication
  slug: potto-app-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Potto Domain Security
  slug: potto-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: potto-app-main
  slug: potto-app-main
  url: https://artifacts.apis.io/potto-app/skills/potto-app-main.md
slug: potto-app
tags:
- Language Learning
- Japanese
- Education
- Mobile App
- Culture
website: https://potto.app/
---
