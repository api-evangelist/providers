---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: HTTPie Agentic Access
  operation_count: 2
  slug: httpie-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://httpie.io
  baseurl_source: spec
  description: The App API from HTTPie — 1 operation(s) for app.
  name: HTTPie App API
  slug: httpie-app-api
- baseURL: https://httpie.io
  baseurl_source: spec
  conformant_ops: 0
  description: The Hello API from HTTPie — 1 operation(s) for hello.
  name: HTTPie Hello API
  slug: httpie-hello-api
artifact_total: 15
collections:
- collection_type: open
  name: HTTPie App API
  slug: open-httpie-app-api
- collection_type: open
  name: HTTPie App Hello API
  slug: open-httpie-hello-api
- collection_type: open
  name: HTTPie API
  slug: open-httpie-httpie
common:
- group: commercial
  href: https://artifacts.apis.io/httpie/plans/httpie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/httpie-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/httpie/rate-limits/httpie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/httpie-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/httpie/finops/httpie-finops.yml
  title: ''
  type: FinOps
  url: finops/httpie-finops.yml
- group: other
  href: https://artifacts.apis.io/httpie/vendor-facets/httpie-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/httpie-vendor-facets.yml
- group: agent
  href: https://artifacts.apis.io/httpie/agentic-access/httpie-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/httpie-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/httpie/security/httpie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/httpie-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/httpie
- group: company
  title: ''
  type: Website
  url: https://httpie.io/
- group: docs
  title: ''
  type: Documentation
  url: https://httpie.io/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/httpie
- group: start
  title: ''
  type: Signup
  url: https://httpie.io/app
- group: company
  title: ''
  type: Blog
  url: https://httpie.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://httpie.io/pricing
created: '2025-01-08'
description: HTTPie is a user-friendly command-line and web-based HTTP client designed for testing, debugging, and interacting with APIs and HTTP services. It provides expressive syntax that mirrors actual HTTP requests, formatted and syntax-highlighted output, native JSON support, file uploads, form submissions, persistent sessions, multiple authentication schemes (basic, digest, bearer, .netrc, and an extensible plugin system covering OAuth, AWS, NTLM, and more), download mode similar to wget, HTTPS and proxy support, and cross-platform installation across Linux, macOS, Windows, and FreeBSD. The companion HTTPie web app and Desktop client layer a graphical interface over the same request and response model that the CLI exposes.
finops:
- has_sources: false
  method: generated
  name: HTTPie Finops
  primary_unit: request
  service_category: API
  slug: httpie-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/httpie.png
json_schemas:
- name: HTTPie Request
  property_count: 8
  slug: request
- name: HTTPie Response
  property_count: 8
  slug: response
- name: HTTPie Session
  property_count: 6
  slug: session
jsonld:
- class_count: 22
  name: Httpie Context
  property_count: 0
  slug: httpie-context
layout: provider
modified: '2026-05-19'
name: HTTPie
nav: Providers
network: true
overview: 'HTTPie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: App API and Hello API. Tagged areas include API Client, API Testing, CLI, Clients, and Command Line.


  The HTTPie catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HTTPie''s developer surface includes documentation, signup flow, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: HTTPie Plans Pricing
  plan_count: 3
  slug: httpie-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: HTTPie Rate Limits
  slug: httpie-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: HTTPie — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: httpie-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 31.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.74
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.7
    catalog_earned_first_party: 0.0
    catalog_gap: 60.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 9.8
    contract_quality: 61.9
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 30.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/httpie/httpie-2026-06-20T182915.png
security:
- kind: domain-security
  name: HTTPie Domain Security
  slug: httpie-domain-security
  summary_line: TLSv1.3 · HSTS
slug: httpie
tags:
- API Client
- API Testing
- CLI
- Clients
- Command Line
- Developer Tools
- HTTP
- Open Source
- Sessions
website: https://httpie.io/
---
