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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: RoleDawn Agentic Access
  operation_count: 7
  slug: roledawn-com-agentic-access
  summary_line: 7 operations
api_count: 3
apis:
- baseURL: https://roledawn.com
  baseurl_source: declared
  description: App Store and Google Play app metadata and reviews
  name: RoleDawn Apps API
  slug: roledawn-com-apps-api
- baseURL: https://roledawn.com
  baseurl_source: declared
  description: Open jobs on a company's ATS job board
  name: RoleDawn Jobs API
  slug: roledawn-com-jobs-api
- baseURL: https://roledawn.com
  baseurl_source: declared
  description: Companies with roles in a family new on their job board, or a hiring surge
  name: RoleDawn Signals API
  slug: roledawn-com-signals-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/roledawn-com/capabilities/roledawn-com-capability-edges.yml
  title: RoleDawn Business Capability Map
  type: CapabilityMap
  url: capabilities/roledawn-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/roledawn-com/agentic-access/roledawn-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/roledawn-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/roledawn-com/plans/roledawn-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roledawn-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/roledawn-com/rules/roledawn-com-rules.yml
  title: ''
  type: Spectral
  url: rules/roledawn-com-rules.yml
- group: design
  href: https://artifacts.apis.io/roledawn-com/json-ld/roledawn-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/roledawn-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/roledawn-com/vocabulary/roledawn-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roledawn-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/roledawn-com/data-model/roledawn-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/roledawn-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/roledawn-com/errors/roledawn-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/roledawn-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/roledawn-com/conformance/roledawn-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roledawn-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roledawn-com/llms/roledawn-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roledawn-com-llms.txt
- group: other
  href: https://artifacts.apis.io/roledawn-com/hosts/roledawn-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roledawn-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/roledawn-com/vendors/roledawn-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roledawn-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roledawn.com/terms
- group: operate
  title: ''
  type: Support
  url: https://roledawn.com/hiring/support
- group: auth
  title: ''
  type: Security
  url: https://roledawn.com/first-hire/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roledawn.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://roledawn.com/pricing
- group: start
  title: ''
  type: Login
  url: https://roledawn.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://roledawn.com/guides/google-play-reviews-api
- group: company
  title: ''
  type: Blog
  url: https://roledawn.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://roledawn.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/roledawn-com/authentication/roledawn-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roledawn-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/roledawn-com/security/roledawn-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roledawn-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roledawn.com/
created: '2026-11-23'
description: RoleDawn offers a hiring‑signals tool that monitors 4,481 tech‑company career pages and delivers daily lists of companies posting new roles in the teams that B2B sales teams sell to. The signals are sent each morning to Slack or email and include a link to the original job posting. Plans are priced per team, not per seat, with free trials and no credit‑card required.
image: https://roledawn.com/og/default.png
json_schemas:
- name: AppReviewsResponse
  property_count: 15
  slug: roledawn-com-app-reviews-response
- name: App
  property_count: 32
  slug: roledawn-com-app
- name: JobsResponse
  property_count: 11
  slug: roledawn-com-jobs-response
- name: SignalList
  property_count: 15
  slug: roledawn-com-signal-list
jsonld:
- class_count: 8
  name: Roledawn Com Context
  property_count: 94
  slug: roledawn-com-context
layout: provider
modified: '2026-11-23'
name: RoleDawn
nav: Providers
network: true
overview: 'RoleDawn publishes 3 API contracts indexed on the [APIs.io](https://apis.io/) network: Apps API, Jobs API, and Signals API. Tagged areas include Hiring signals and B2B Sales.


  The RoleDawn catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RoleDawn''s developer surface includes support, pricing, documentation, engineering blog, API reference, authentication, and 18 more developer resources.'
plans:
- name: RoleDawn Plans Pricing
  plan_count: 4
  slug: roledawn-com-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: RoleDawn API Rules
  rule_count: 67
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 2
  slug: roledawn-com-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 46.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.4
  coverage:
    artifact_dirs: 22
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 27.9
    discoverability: 69.6
    operational_transparency: 4.8
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: RoleDawn Authentication
  slug: roledawn-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: RoleDawn Domain Security
  slug: roledawn-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: roledawn-com
tags:
- Hiring signals
- B2B Sales
website: https://roledawn.com/
---
