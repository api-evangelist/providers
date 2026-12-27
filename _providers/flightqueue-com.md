---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: half
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: FlightQueue Agentic Access
  operation_count: 8
  slug: flightqueue-com-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 1
apis:
- description: Real-time airport wait times and related data
  name: FlightQueue API
  slug: flightqueue-api
- baseURL: https://flightqueue.com/api/v1
  baseurl_source: declared
  description: Airport directory, wait times, delays, predictions, history and fast track.
  name: FlightQueue Airports API
  slug: flightqueue-com-airports-api
- baseURL: https://flightqueue.com/api/v1
  baseurl_source: declared
  description: Wait-time alerts for the key owner.
  name: FlightQueue Alerts API
  slug: flightqueue-com-alerts-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/flightqueue-com/agentic-access/flightqueue-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flightqueue-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/flightqueue-com/plans/flightqueue-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flightqueue-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flightqueue-com/rules/flightqueue-com-rules.yml
  title: ''
  type: Spectral
  url: rules/flightqueue-com-rules.yml
- group: design
  href: https://artifacts.apis.io/flightqueue-com/vocabulary/flightqueue-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flightqueue-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/flightqueue-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/flightqueue-com/cli/flightqueue-com-cli.yml
  title: ''
  type: CLI
  url: cli/flightqueue-com-cli.yml
- group: design
  href: https://artifacts.apis.io/flightqueue-com/errors/flightqueue-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flightqueue-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flightqueue-com/conformance/flightqueue-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flightqueue-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flightqueue-com/llms/flightqueue-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flightqueue-com-llms.txt
- group: other
  href: https://artifacts.apis.io/flightqueue-com/a2a/flightqueue-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/flightqueue-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/flightqueue-com/well-known/flightqueue-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flightqueue-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/flightqueue-com/hosts/flightqueue-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flightqueue-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/flightqueue-com/vendors/flightqueue-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flightqueue-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flightqueue.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flightqueue.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://flightqueue.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://flightqueue.com/press
- group: start
  title: ''
  type: Login
  url: https://flightqueue.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://flightqueue.com/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://flightqueue.com/developers
- group: company
  title: ''
  type: Blog
  url: https://flightqueue.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://flightqueue.com/features/ai-setup
- group: docs
  title: ''
  type: APIReference
  url: https://flightqueue.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/flightqueue-com/authentication/flightqueue-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flightqueue-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flightqueue-com/security/flightqueue-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flightqueue-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flightqueue.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://flightqueue.com/.well-known/agent-skills/index.json
created: '2026-11-08'
description: FlightQueue provides real‑time airport security wait times, TSA and immigration queue estimates, and predictive analytics for over 8,000 airports worldwide. The service offers live data feeds, historical trends, and AI‑ready endpoints that enable developers and autonomous agents to integrate airport intelligence into applications without human interaction.
image: https://og-image-api.merchantai.workers.dev/?title=FlightQueue&subtitle=Real-Time+Airport+Wait+Times&template=aviation&type=og
layout: provider
modified: '2026-11-08'
name: FlightQueue
nav: Providers
network: true
overview: 'FlightQueue publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Airports API, Alerts API, and 1 more. Tagged areas include Airport, Real-Time Data, Travel, and Aviation.


  The FlightQueue catalog on APIs.io includes 1 Spectral governance ruleset.


  FlightQueue''s developer surface includes CLI, pricing, documentation, engineering blog, getting-started guide, API reference, authentication, and 20 more developer resources.'
plans:
- name: FlightQueue Plans Pricing
  plan_count: 4
  slug: flightqueue-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: FlightQueue API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: flightqueue-com-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 50.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.49
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.7
    developer_ergonomics: 62.2
    discoverability: 76.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: FlightQueue Authentication
  slug: flightqueue-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: FlightQueue Domain Security
  slug: flightqueue-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: flightqueue-com-airport-wait-info
  slug: flightqueue-com-airport-wait-info
  url: https://artifacts.apis.io/flightqueue-com/skills/flightqueue-com-airport-wait-info.md
slug: flightqueue-com
tags:
- Airport
- Real-Time Data
- Travel
- Aviation
website: https://flightqueue.com/
---
