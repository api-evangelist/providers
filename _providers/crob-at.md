---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: crob.at Agentic Access
  operation_count: 10
  slug: crob-at-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- baseURL: https://crob.at
  baseurl_source: spec
  conformant_ops: 1
  description: Optional same-origin helpers that use a crob.at browser session.
  name: crob.at Account API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the signed-in user
    question: Who am I signed in as on crob.at?
  - id: createShowdownAssertion
    intent: Start a Showdown challenge assertion
    question: How do I generate a Pokemon Showdown assertion from my own browser?
  phrasing_ops: 2
  slug: crob-at-account-api
- baseURL: https://crob.at
  baseurl_source: spec
  description: Send product feedback to the crob.at team.
  name: crob.at Feedback API
  phrasing_intents:
  - id: sendFeedback
    intent: Send feedback
    question: How do I send feedback to crob.at?
  phrasing_ops: 1
  slug: crob-at-feedback-api
- baseURL: https://crob.at
  baseurl_source: spec
  description: Generate and optionally save competitive random teams.
  name: crob.at Generation API
  phrasing_intents:
  - id: generateRandomTeam
    intent: Generate a random competitive team
    question: Can I get a random team for a Showdown format?
  - id: saveRandomTeam
    intent: Save a generated team as a permanent link
    question: How do I save a team I generated so I can share it?
  phrasing_ops: 2
  slug: crob-at-generation-api
- baseURL: https://crob.at
  baseurl_source: spec
  conformant_ops: 0
  description: Read sample teams and Pokemon reference data.
  name: crob.at Reference API
  phrasing_intents:
  - id: listSampleTeams
    intent: List Smogon sample teams for a tier
    question: What sample teams does Smogon publish for a competitive tier?
  - id: getTypeChartData
    intent: Get Pokemon types for the type chart
    question: Which Pokemon types are used in the interactive type chart?
  phrasing_ops: 2
  slug: crob-at-reference-api
- baseURL: https://crob.at
  baseurl_source: spec
  description: Create and retrieve shareable Pokemon Showdown teams.
  name: crob.at Teams API
  phrasing_intents:
  - id: getTeamBySlug
    intent: Get a saved Showdown team by slug
    question: How do I load a single team I saved to crob.at?
  - id: getTeamInPasteBySlug
    intent: Get one team from a multi-team paste
    question: How do I pull a specific team out of a multi-team paste?
  - id: createTeam
    intent: Create and share a Showdown team
    question: How do I create a shareable Pokemon Showdown team from exports?
  phrasing_ops: 3
  slug: crob-at-teams-api
artifact_total: 16
common:
- group: auth
  href: https://artifacts.apis.io/crob-at/security/crob-at-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crob-at-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/crob-at/authentication/crob-at-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crob-at-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://crob.at
- group: start
  title: ''
  type: Portal
  url: https://crob.at/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crob.at/api#terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crob.at/privacy
- group: operate
  title: ''
  type: Support
  url: https://crob.at/contact
- group: start
  title: ''
  type: SignUp
  url: https://crob.at/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://crob.at/api#plans
- group: commercial
  href: https://artifacts.apis.io/crob-at/plans/crob-at-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crob-at-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crob-at/rate-limits/crob-at-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crob-at-rate-limits.yml
- group: auth
  title: ''
  type: Security
  url: https://crob.at/api#security
- group: auth
  href: https://artifacts.apis.io/crob-at/security/crob-at-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crob-at-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/crob-at/well-known/crob-at-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crob-at-well-known.yml
- group: other
  href: https://artifacts.apis.io/crob-at/well-known/crob-at-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/crob-at-api-catalog.json
- group: start
  href: https://artifacts.apis.io/crob-at/well-known/crob-at-api-onboarding.json
  title: ''
  type: APIOnboarding
  url: well-known/crob-at-api-onboarding.json
- group: other
  href: https://artifacts.apis.io/crob-at/well-known/crob-at-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/crob-at-robots.txt
- group: agent
  href: https://artifacts.apis.io/crob-at/llms/crob-at-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crob-at-llms.txt
- group: design
  href: https://artifacts.apis.io/crob-at/rules/crob-at-spectral.yaml
  title: ''
  type: SpectralRules
  url: rules/crob-at-spectral.yaml
- group: design
  href: https://artifacts.apis.io/crob-at/conventions/crob-at-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crob-at-conventions.yml
- group: design
  href: https://artifacts.apis.io/crob-at/conventions/crob-at-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/crob-at-conventions.yml
- group: design
  href: https://artifacts.apis.io/crob-at/errors/crob-at-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crob-at-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crob-at/lifecycle/crob-at-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crob-at-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crob-at/conformance/crob-at-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crob-at-conformance.yml
- group: design
  href: https://artifacts.apis.io/crob-at/data-model/crob-at-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crob-at-data-model.yml
- group: other
  href: https://artifacts.apis.io/crob-at/overlays/crob-at-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crob-at-rest-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/crob-at/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/crob-at/agentic-access/crob-at-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crob-at-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/crob-at/terms/crob-at-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crob-at-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crob-at/privacy/crob-at-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crob-at-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crob-at/eligibility/crob-at-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crob-at-eligibility.yml
created: '2026-07-20'
description: Free, no-login web tool for sharing Pokémon Showdown teams as visual pages, with an anonymous keyless public REST API for creating and retrieving team links, generating usage-weighted random teams, and fetching Smogon sample teams and Pokémon type reference data. Publishes an OpenAPI 3.1 contract, APIs.json, an RFC 9727 api-catalog, llms.txt, and markdown twins of every team page for AI agents.
finops:
- has_sources: true
  method: derived
  name: crob.at Finops
  primary_unit: ''
  service_category: ''
  slug: crob-at-finops
  template: true
layout: provider
modified: '2026-09-03'
name: crob.at
nav: Providers
network: true
overview: 'crob.at publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Feedback API, Generation API, and 2 more. Tagged areas include Gaming, Esports, Pokemon, Pokemon Showdown, and Team Building.


  The crob.at catalog on APIs.io includes 1 Spectral governance ruleset.


  crob.at''s developer surface includes authentication, developer portal, support, signup flow, pricing, and 26 more developer resources.'
plans:
- name: crob.at Plans Pricing
  plan_count: 1
  slug: crob-at-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: crob.at Rate Limits
  slug: crob-at-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: crob.at — spectral rules
  rule_count: 0
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 0
  slug: crob-at-spectral
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.29
  coverage:
    artifact_dirs: 29
    catalog_earned: 51.3
    catalog_earned_first_party: 20.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 62.4
    developer_ergonomics: 43.6
    discoverability: 67.9
    operational_transparency: 38.1
  previous_composite: 53.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/crob-at/crob-at-2026-07-25T210738.png
security:
- kind: authentication
  name: crob.at Authentication
  slug: crob-at-authentication
  summary_line: none/apiKey · 2 schemes
- kind: domain-security
  name: crob.at Domain Security
  slug: crob-at-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: crob.at Vulnerability Disclosure
  slug: crob-at-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 3
skills:
- name: Generate and save a random competitive team
  slug: crob-at-generate-random-team
  url: https://artifacts.apis.io/crob-at/skills/crob-at-generate-random-team.md
- name: Look up sample teams and type data
  slug: crob-at-lookup-reference-data
  url: https://artifacts.apis.io/crob-at/skills/crob-at-lookup-reference-data.md
- name: Share a Pokemon Showdown team as a visual page
  slug: crob-at-share-showdown-team
  url: https://artifacts.apis.io/crob-at/skills/crob-at-share-showdown-team.md
slug: crob-at
tags:
- Gaming
- Esports
- Pokemon
- Pokemon Showdown
- Team Building
- Content Rendering
- Developer Tools
- REST API
website: https://crob.at
---
