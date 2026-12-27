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
    dynamic_client_registration: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: VenuNite Agentic Access
  operation_count: 2
  slug: venunite-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://venunite.com
  baseurl_source: declared
  description: The Events API from VenuNite, for events.
  name: VenuNite Events API
  slug: venunite-com-events-api
- baseURL: https://venunite.com
  baseurl_source: declared
  description: The Ticket Handoffs API from VenuNite, for ticket handoffs.
  name: VenuNite Ticket Handoffs API
  slug: venunite-com-ticket-handoffs-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/venunite-com/agentic-access/venunite-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/venunite-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/venunite-com/plans/venunite-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/venunite-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/venunite-com/rules/venunite-com-rules.yml
  title: ''
  type: Spectral
  url: rules/venunite-com-rules.yml
- group: design
  href: https://artifacts.apis.io/venunite-com/json-ld/venunite-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/venunite-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/venunite-com/vocabulary/venunite-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/venunite-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/venunite-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/venunite-com/data-model/venunite-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/venunite-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/venunite-com/errors/venunite-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/venunite-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/venunite-com/conformance/venunite-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/venunite-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/venunite-com/llms/venunite-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/venunite-com-llms.txt
- group: other
  href: https://artifacts.apis.io/venunite-com/hosts/venunite-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/venunite-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/venunite-com/vendors/venunite-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/venunite-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://venunite.com/register?callbackUrl=%2Fmy-interests
- group: auth
  href: https://artifacts.apis.io/venunite-com/authentication/venunite-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/venunite-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/venunite-com/security/venunite-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/venunite-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://venunite.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://venunite.com/developers/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://venunite.com/developers/data-api
- group: docs
  title: ''
  type: APIReference
  url: https://venunite.com/v1/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://venunite.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://venunite.com/terms
created: '2026-11-27'
description: VenuNite is a free guide to live events across the United States, aggregating concerts, comedy shows, theater productions, festivals, art exhibitions, trivia nights, and community events from over 73,000 venues in all 50 states. The platform pulls data from Ticketmaster, Eventbrite, and venue websites, refreshing listings multiple times daily. Developers can access the same catalog via a public JSON API, with an OpenAPI specification available for integration into city guides, concierge tools, foot‑traffic models, and other applications.
image: https://venunite.com/api/og?title=Live%20Events%2C%20Concerts%20%26%20More&type=home
json_schemas:
- name: Event
  property_count: 20
  slug: venunite-com-event
jsonld:
- class_count: 4
  name: Venunite Com Context
  property_count: 29
  slug: venunite-com-context
layout: provider
modified: '2026-11-27'
name: VenuNite
nav: Providers
network: true
overview: 'VenuNite publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Events API and Ticket Handoffs API. Tagged areas include Event, Data, US, and Entertainment.


  The VenuNite catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VenuNite''s developer surface includes signup flow, authentication, documentation, API reference, and 17 more developer resources.'
plans:
- name: VenuNite Plans Pricing
  plan_count: 3
  slug: venunite-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: VenuNite API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: venunite-com-rules
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.06
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.2
    catalog_earned_first_party: 12.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 70.6
    developer_ergonomics: 43.5
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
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
    score: 0.0
security:
- kind: authentication
  name: VenuNite Authentication
  slug: venunite-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: VenuNite Domain Security
  slug: venunite-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: venunite-com-data-api
  slug: venunite-com-data-api
  url: https://artifacts.apis.io/venunite-com/skills/venunite-com-data-api.md
slug: venunite-com
tags:
- Event
- Data
- US
- Entertainment
website: https://venunite.com/
---
