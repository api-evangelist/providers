---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: true
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Web analytics API allowing creation of sites, retrieval of stats, and management of keys without requiring an account.
  name: Seenby Analytics API
  slug: seenby-analytics-api
- baseURL: https://seenby.dev
  baseurl_source: declared
  description: Web analytics an agent can set up alone. One request creates a site with no account. A script tag counts people, a short helper on the site's server reports the reads of 27 search and AI robots, signe
  name: Seenby Analytics API Openapi API
  slug: seenby-analytics-api-openapi-api
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/seenby-dev/rate-limits/seenby-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/seenby-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/seenby-dev/plans/seenby-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seenby-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/seenby-dev/rules/seenby-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/seenby-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/seenby-dev/json-ld/seenby-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/seenby-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/seenby-dev/vocabulary/seenby-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seenby-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/seenby-dev/data-model/seenby-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seenby-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/seenby-dev/conventions/seenby-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/seenby-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/seenby-dev/conventions/seenby-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/seenby-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/seenby-dev/authentication/seenby-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seenby-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/seenby-dev/errors/seenby-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/seenby-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/seenby-dev/conformance/seenby-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seenby-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seenby-dev/llms/seenby-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seenby-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/seenby-dev/well-known/seenby-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/seenby-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/seenby-dev/well-known/seenby-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seenby-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/seenby-dev/hosts/seenby-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seenby-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/seenby-dev/vendors/seenby-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seenby-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seenby.dev/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://seenby.dev/status
- group: auth
  title: ''
  type: Security
  url: https://seenby.dev/security
- group: operate
  title: ''
  type: Roadmap
  url: https://seenby.dev/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seenby.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://seenby.dev/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://seenby.dev/docs
- group: auth
  href: https://artifacts.apis.io/seenby-dev/security/seenby-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/seenby-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/seenby-dev/security/seenby-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seenby-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seenby.dev
- group: docs
  title: ''
  type: Documentation
  url: https://seenby.dev/docs/api
created: '2026-12-09'
description: Seenby Analytics provides lightweight web analytics with AI‑crawler insights, requiring no account or API key. It offers a single‑request installation that tracks visitors, page views, traffic sources, and which search engines or AI assistants read each page. Data is stored in Europe, no cookies or personal identifiers are set, and results are available via a free GET endpoint. The service emphasizes privacy‑first design, GDPR compliance, and easy integration for agents and developers.
image: https://seenby.dev/og.png
json_schemas:
- name: DeleteResult
  property_count: 9
  slug: seenby-dev-delete-result
- name: Keys
  property_count: 9
  slug: seenby-dev-keys
- name: RobotRead
  property_count: 13
  slug: seenby-dev-robot-read
- name: SiteInfo
  property_count: 9
  slug: seenby-dev-site-info
- name: Site
  property_count: 12
  slug: seenby-dev-site
- name: Stats
  property_count: 23
  slug: seenby-dev-stats
jsonld:
- class_count: 12
  name: Seenby Dev Context
  property_count: 68
  slug: seenby-dev-context
layout: provider
modified: '2026-12-09'
name: Seenby Analytics
nav: Providers
network: true
overview: 'Seenby Analytics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API Openapi API, and 1 more. Tagged areas include Company, Analytics, Web Analytics, Artificial Intelligence, and Privacy.


  The Seenby Analytics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Seenby Analytics'' developer surface includes authentication, pricing, getting-started guide, documentation, and 23 more developer resources.'
plans:
- name: Seenby Analytics Plans Pricing
  plan_count: 1
  slug: seenby-dev-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 4
  name: Seenby Analytics Rate Limits
  slug: seenby-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Seenby Analytics API Rules
  rule_count: 71
  severity_counts:
    error: 65
    hint: 0
    info: 2
    warn: 4
  slug: seenby-dev-rules
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.72
  coverage:
    artifact_dirs: 20
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 32.6
    discoverability: 80.4
    operational_transparency: 57.1
  previous_composite: 49.7
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Seenby Analytics Authentication
  slug: seenby-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Seenby Analytics Domain Security
  slug: seenby-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Seenby Analytics Vulnerability Disclosure
  slug: seenby-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: seenby-dev
tags:
- Company
- Analytics
- Web Analytics
- Artificial Intelligence
- Privacy
website: https://seenby.dev
---
