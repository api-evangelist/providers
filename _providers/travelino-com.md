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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 2
  name: Travelino Agentic Access
  operation_count: 77
  slug: travelino-com-agentic-access
  summary_line: 77 operations · 44 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://travelino.com/api/v1
  baseurl_source: declared
  description: 'JSON-over-HTTPS REST API for Travelino hosts, property managers, channel managers and guests: manage listings, photos, calendar pricing and availability, reservations, payouts, message threads, team m'
  name: Travelino API
  slug: travelino-api
artifact_total: 11
asyncapis:
- description: ''
  name: Travelino Com Webhooks Catalog
  slug: travelino-com-webhooks-catalog
common:
- group: other
  href: https://artifacts.apis.io/travelino-com/capabilities/travelino-com-capability-edges.yml
  title: Travelino Business Capability Map
  type: CapabilityMap
  url: capabilities/travelino-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/travelino-com/agentic-access/travelino-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/travelino-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/travelino-com/rate-limits/travelino-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/travelino-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/travelino-com/plans/travelino-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/travelino-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/travelino-com/rules/travelino-com-rules.yml
  title: ''
  type: Spectral
  url: rules/travelino-com-rules.yml
- group: design
  href: https://artifacts.apis.io/travelino-com/json-ld/travelino-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/travelino-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/travelino-com/vocabulary/travelino-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/travelino-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/travelino-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/travelino-com/asyncapi/travelino-com-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/travelino-com-webhooks-catalog.yml
- group: design
  href: https://artifacts.apis.io/travelino-com/data-model/travelino-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/travelino-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/travelino-com/conventions/travelino-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/travelino-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/travelino-com/sandbox/travelino-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/travelino-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/travelino-com/errors/travelino-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/travelino-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/travelino-com/conformance/travelino-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/travelino-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/travelino-com/llms/travelino-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/travelino-com-llms.txt
- group: other
  href: https://artifacts.apis.io/travelino-com/hosts/travelino-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/travelino-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/travelino-com/authentication/travelino-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/travelino-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/travelino-com/security/travelino-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/travelino-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://travelino.com/
- group: docs
  title: ''
  type: Documentation
  url: https://travelino.com/developers/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://travelino.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://travelino.com/api/v1/reference
- group: start
  title: ''
  type: SignUp
  url: https://travelino.com/signup/
- group: start
  title: ''
  type: Login
  url: https://travelino.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://travelino.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://travelino.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://travelino.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://travelino.com/newsroom/
- group: commercial
  title: ''
  type: Pricing
  url: https://travelino.com/developers/
created: '2026-11-27'
description: 'Travelino is a vacation rental marketplace that lets guests book homes directly from owners with no guest booking fee, while hosts pay a small service fee per booking. The Travelino API exposes everything a host does on the website (account signup, listings, photos, calendar pricing and availability, reservations, payouts, messaging, team access and webhooks) plus the guest side: searching homes, quoting exact prices and booking.'
image: https://travelino.com/assets/img/og/travelino-og.png
jsonld:
- class_count: 2
  name: Travelino Com Context
  property_count: 12
  slug: travelino-com-context
layout: provider
modified: '2026-11-27'
name: Travelino
nav: Providers
network: true
overview: 'Travelino publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Vacation Rentals, Hospitality, and Booking.


  The Travelino catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Travelino''s developer surface includes sandbox, authentication, documentation, API reference, signup flow, support, engineering blog, and 22 more developer resources.'
plans:
- name: Travelino Plans Pricing
  plan_count: 2
  slug: travelino-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: Travelino Rate Limits
  slug: travelino-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Travelino API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 3
  slug: travelino-com-rules
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.17
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 20.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 67.4
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Travelino Authentication
  slug: travelino-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Travelino Domain Security
  slug: travelino-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: travelino-book-a-stay
  slug: travelino-com-book-a-stay
  url: https://artifacts.apis.io/travelino-com/skills/travelino-com-book-a-stay.md
- name: travelino-list-a-home
  slug: travelino-com-list-a-home
  url: https://artifacts.apis.io/travelino-com/skills/travelino-com-list-a-home.md
slug: travelino-com
tags:
- Company
- Travel
- Vacation Rentals
- Hospitality
- Booking
- Marketplace
- Property Management
website: https://travelino.com/
---
