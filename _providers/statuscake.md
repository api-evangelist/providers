---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API for StatusCake monitoring services
  name: StatusCake API
  slug: statuscake-api-2
- baseURL: https://api.statuscake.com
  baseurl_source: declared
  description: 'StatusCake API as documented publicly: 48 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: StatusCake API
  slug: statuscake-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/statuscake/capabilities/statuscake-capability-edges.yml
  title: StatusCake Business Capability Map
  type: CapabilityMap
  url: capabilities/statuscake-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.statuscake.com/guides/sdks/quickstart
- group: operate
  href: https://artifacts.apis.io/statuscake/rate-limits/statuscake-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/statuscake-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/statuscake/plans/statuscake-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/statuscake-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/statuscake/rules/statuscake-rules.yml
  title: ''
  type: Spectral
  url: rules/statuscake-rules.yml
- group: design
  href: https://artifacts.apis.io/statuscake/json-ld/statuscake-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/statuscake-context.jsonld
- group: design
  href: https://artifacts.apis.io/statuscake/vocabulary/statuscake-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/statuscake-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/statuscake/data-model/statuscake-data-model.yml
  title: ''
  type: DataModel
  url: data-model/statuscake-data-model.yml
- group: design
  href: https://artifacts.apis.io/statuscake/conventions/statuscake-conventions.yml
  title: ''
  type: Conventions
  url: conventions/statuscake-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.statuscake.com/trust/
- group: auth
  href: https://artifacts.apis.io/statuscake/authentication/statuscake-authentication.yml
  title: ''
  type: Authentication
  url: authentication/statuscake-authentication.yml
- group: design
  href: https://artifacts.apis.io/statuscake/conformance/statuscake-conformance.yml
  title: ''
  type: Conformance
  url: conformance/statuscake-conformance.yml
- group: other
  href: https://artifacts.apis.io/statuscake/hosts/statuscake-hosts.yml
  title: ''
  type: Hosts
  url: hosts/statuscake-hosts.yml
- group: other
  href: https://artifacts.apis.io/statuscake/vendors/statuscake-vendors.yml
  title: ''
  type: Vendors
  url: vendors/statuscake-vendors.yml
- group: build
  href: https://artifacts.apis.io/statuscake/packages/statuscake-packages.yml
  title: ''
  type: SDKs
  url: packages/statuscake-packages.yml
- group: build
  href: https://artifacts.apis.io/statuscake/packages/statuscake-packages.yml
  title: ''
  type: Packages
  url: packages/statuscake-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.statuscake.com/
- group: auth
  href: https://artifacts.apis.io/statuscake/security/statuscake-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/statuscake-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/statuscake/security/statuscake-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statuscake-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://statuscake.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.statuscake.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.statuscake.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://developers.statuscake.com/api
- group: operate
  title: ''
  type: Support
  url: https://www.statuscake.com/kb
- group: company
  title: ''
  type: Blog
  url: https://www.statuscake.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StatusCakeDev
- group: commercial
  title: ''
  type: Pricing
  url: https://www.statuscake.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.statuscake.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.statuscake.com/privacy-policy/
coverage:
  checked: '2026-11-16'
  detail: Developer portal provides API docs but no OpenAPI or other machine‑readable contract is publicly available.
  evidence:
  - status: 200
    url: https://developers.statuscake.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: StatusCake provides uptime, page speed, SSL, domain and server monitoring services, offering real‑time alerts, detailed performance insights, and status pages for websites and APIs. Their platform includes a public API and developer portal for automating monitoring tasks, along with integrations, pricing plans, and a knowledge base to help users maintain reliable online services.
image: https://www.statuscake.com/wp-content/uploads/2024/07/cs-og-img.png
json_schemas:
- name: GetResponse
  property_count: 2
  slug: statuscake-get-response
- name: GetV1UptimeLocationsResponse
  property_count: 1
  slug: statuscake-get-v1-uptime-locations-response
- name: GetV1UptimeResponse
  property_count: 2
  slug: statuscake-get-v1-uptime-response
- name: PostV1UptimeResponse
  property_count: 1
  slug: statuscake-post-v1-uptime-response
jsonld:
- class_count: 4
  name: Statuscake Context
  property_count: 3
  slug: statuscake-context
layout: provider
modified: '2026-11-16'
name: StatusCake
nav: Providers
network: true
overview: 'StatusCake is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Monitoring, Uptime, and Performance.


  The StatusCake catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StatusCake''s developer surface includes getting-started guide, authentication, documentation, API reference, support, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: StatusCake Plans Pricing
  plan_count: 4
  slug: statuscake-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: StatusCake Rate Limits
  slug: statuscake-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: StatusCake API Rules
  rule_count: 41
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 2
  slug: statuscake-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 43.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.2
  coverage:
    artifact_dirs: 23
    catalog_earned: 66.8
    catalog_earned_first_party: 20.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 24.3
    developer_ergonomics: 62.8
    discoverability: 48.2
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.2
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: StatusCake Authentication
  slug: statuscake-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: StatusCake Domain Security
  slug: statuscake-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: StatusCake Trust Center
  slug: statuscake-trust-center
  summary_line: SOC 2, ISO 27001
slug: statuscake
tags:
- Company
- Monitoring
- Uptime
- Performance
website: https://statuscake.com/
---
