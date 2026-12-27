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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: true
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: stackscope-dev Agentic Access
  operation_count: 11
  slug: stackscope-dev-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- description: 'Read-only access to the FirstSited corpus of newly launched websites: the technologies each one shipped with.'
  name: FirstSited API
  slug: firstsited-api
- baseURL: https://firstsited.com/api/v1
  baseurl_source: declared
  description: The Breakdown API from stackscope-dev — 1 operation(s) for breakdown.
  name: stackscope-dev Breakdown API
  slug: stackscope-dev-breakdown-api
- baseURL: https://firstsited.com/api/v1
  baseurl_source: declared
  description: The Export API from stackscope-dev — 1 operation(s) for export.
  name: stackscope-dev Export API
  slug: stackscope-dev-export-api
- baseURL: https://firstsited.com/api/v1
  baseurl_source: declared
  description: The Launches API from stackscope-dev — 1 operation(s) for launches.
  name: stackscope-dev Launches API
  slug: stackscope-dev-launches-api
- baseURL: https://firstsited.com/api/v1
  baseurl_source: declared
  description: The Lookup API from stackscope-dev — 1 operation(s) for lookup.
  name: stackscope-dev Lookup API
  slug: stackscope-dev-lookup-api
- baseURL: https://firstsited.com/api/v1
  baseurl_source: declared
  description: The Status API from stackscope-dev — 1 operation(s) for status.
  name: stackscope-dev Status API
  slug: stackscope-dev-status-api
- baseURL: https://firstsited.com/api/v1
  baseurl_source: declared
  description: The Tech API from stackscope-dev — 2 operation(s) for tech.
  name: stackscope-dev Tech API
  slug: stackscope-dev-tech-api
- baseURL: https://firstsited.com/api/v1
  baseurl_source: declared
  description: The Trends API from stackscope-dev — 1 operation(s) for trends.
  name: stackscope-dev Trends API
  slug: stackscope-dev-trends-api
- baseURL: https://firstsited.com/api/v1
  baseurl_source: declared
  description: The Watches API from stackscope-dev — 2 operation(s) for watches.
  name: stackscope-dev Watches API
  slug: stackscope-dev-watches-api
artifact_total: 15
common:
- group: company
  title: ''
  type: Website
  url: https://stackscope.dev/
- group: agent
  href: https://artifacts.apis.io/stackscope-dev/agentic-access/stackscope-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stackscope-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/stackscope-dev/plans/stackscope-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stackscope-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stackscope-dev/rules/stackscope-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/stackscope-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/stackscope-dev/json-ld/stackscope-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stackscope-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/stackscope-dev/vocabulary/stackscope-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stackscope-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stackscope-dev/data-model/stackscope-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stackscope-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/stackscope-dev/errors/stackscope-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stackscope-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stackscope-dev/conformance/stackscope-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stackscope-dev-conformance.yml
- group: auth
  href: https://artifacts.apis.io/stackscope-dev/well-known/stackscope-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stackscope-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/stackscope-dev/well-known/stackscope-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stackscope-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/stackscope-dev/hosts/stackscope-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stackscope-dev-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firstsited.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firstsited.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://firstsited.com/pricing
- group: start
  title: ''
  type: Login
  url: https://firstsited.com/account/login
- group: company
  title: ''
  type: Blog
  url: https://firstsited.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://firstsited.com/docs
- group: auth
  href: https://artifacts.apis.io/stackscope-dev/authentication/stackscope-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stackscope-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stackscope-dev/security/stackscope-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stackscope-dev-domain-security.yml
created: '2026-11-25'
description: 'stackscope-dev is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://firstsited.com/og/home.png?v=20261125
jsonld:
- class_count: 2
  name: Stackscope Dev Context
  property_count: 3
  slug: stackscope-dev-context
layout: provider
modified: '2026-11-25'
name: stackscope-dev
nav: Providers
network: true
overview: 'stackscope-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Breakdown API, Export API, Launches API, and 6 more. Tagged areas include Company.


  The stackscope-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  stackscope-dev''s developer surface includes pricing, engineering blog, API reference, authentication, and 16 more developer resources.'
plans:
- name: stackscope-dev Plans Pricing
  plan_count: 3
  slug: stackscope-dev-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: stackscope-dev API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 2
  slug: stackscope-dev-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.59
  coverage:
    artifact_dirs: 19
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.4
    developer_ergonomics: 20.9
    discoverability: 39.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: stackscope-dev Authentication
  slug: stackscope-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: stackscope-dev Domain Security
  slug: stackscope-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: stackscope-dev
tags:
- Company
website: https://stackscope.dev/
---
