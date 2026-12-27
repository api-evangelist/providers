---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Puma Agentic Access
  operation_count: 10
  slug: puma-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- description: Puma ships with an optional control/status HTTP application that can be bound to a local port or Unix socket and queried for runtime statistics (busy threads, worker status, backlog) and lifecycle con
  name: Puma Control/Status Application
  slug: control-app
- baseURL: http://127.0.0.1:9293
  baseurl_source: declared
  description: The Gc API from Puma — 1 operation(s) for gc.
  name: Puma Gc API
  slug: puma-gc-api
- baseURL: http://127.0.0.1:9293
  baseurl_source: declared
  description: The Gc Stats API from Puma — 1 operation(s) for gc stats.
  name: Puma Gc Stats API
  slug: puma-gc-stats-api
- baseURL: http://127.0.0.1:9293
  baseurl_source: declared
  description: The Halt API from Puma — 1 operation(s) for halt.
  name: Puma Halt API
  slug: puma-halt-api
- baseURL: http://127.0.0.1:9293
  baseurl_source: declared
  description: The Phased Restart API from Puma — 1 operation(s) for phased restart.
  name: Puma Phased Restart API
  slug: puma-phased-restart-api
- baseURL: http://127.0.0.1:9293
  baseurl_source: declared
  description: The Refork API from Puma — 1 operation(s) for refork.
  name: Puma Refork API
  slug: puma-refork-api
- baseURL: http://127.0.0.1:9293
  baseurl_source: declared
  description: The Reload Worker Directory API from Puma — 1 operation(s) for reload worker directory.
  name: Puma Reload Worker Directory API
  slug: puma-reload-worker-directory-api
- baseURL: http://127.0.0.1:9293
  baseurl_source: declared
  description: The Restart API from Puma — 1 operation(s) for restart.
  name: Puma Restart API
  slug: puma-restart-api
- baseURL: http://127.0.0.1:9293
  baseurl_source: declared
  description: The Stats API from Puma — 1 operation(s) for stats.
  name: Puma Stats API
  slug: puma-stats-api
- baseURL: http://127.0.0.1:9293
  baseurl_source: declared
  description: The Stop API from Puma — 1 operation(s) for stop.
  name: Puma Stop API
  slug: puma-stop-api
- baseURL: http://127.0.0.1:9293
  baseurl_source: declared
  description: The Thread Backtraces API from Puma — 1 operation(s) for thread backtraces.
  name: Puma Thread Backtraces API
  slug: puma-thread-backtraces-api
artifact_total: 26
collections:
- collection_type: open
  name: Puma Control/Status Application Gc API
  slug: open-puma-gc-api
- collection_type: open
  name: Puma Control/Status Application Gc Gc Stats API
  slug: open-puma-gc-stats-api
- collection_type: open
  name: Puma Control/Status Application Gc Halt API
  slug: open-puma-halt-api
- collection_type: open
  name: Puma Control/Status Application Gc Phased Restart API
  slug: open-puma-phased-restart-api
- collection_type: open
  name: Puma Control/Status Application Gc Refork API
  slug: open-puma-refork-api
- collection_type: open
  name: Puma Control/Status Application Gc Reload Worker Directory API
  slug: open-puma-reload-worker-directory-api
- collection_type: open
  name: Puma Control/Status Application Gc Restart API
  slug: open-puma-restart-api
- collection_type: open
  name: Puma Control/Status Application Gc Stats API
  slug: open-puma-stats-api
- collection_type: open
  name: Puma Control/Status Application Gc Stop API
  slug: open-puma-stop-api
- collection_type: open
  name: Puma Control/Status Application Gc Thread Backtraces API
  slug: open-puma-thread-backtraces-api
- collection_type: open
  name: Puma Control/Status Application API
  slug: open-puma
common:
- group: operate
  title: ''
  type: Releases
  url: https://github.com/puma/puma/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/puma/puma/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/puma/puma/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/puma/puma/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/puma/agentic-access/puma-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/puma-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/puma/security/puma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/puma-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/puma/authentication/puma-authentication.yml
  title: ''
  type: Authentication
  url: authentication/puma-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/puma
- group: company
  title: ''
  type: Website
  url: https://puma.io
- group: docs
  title: ''
  type: Documentation
  url: https://puma.io/puma/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/puma
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/puma/puma
- group: other
  title: ''
  type: RubyGems
  url: https://rubygems.org/gems/puma
- group: operate
  title: ''
  type: Issues
  url: https://github.com/puma/puma/issues
- group: operate
  title: ''
  type: Forums
  url: https://github.com/puma/puma/discussions
- group: commercial
  title: ''
  type: License
  url: https://github.com/puma/puma/blob/master/LICENSE
- group: commercial
  href: https://artifacts.apis.io/puma/terms/puma-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/puma-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/puma/data-license/puma-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/puma-data-license.yml
created: '2026-05-11'
description: Puma is a simple, fast, multi-threaded, and highly parallel HTTP 1.1 server for Ruby/Rack applications. It is the most popular Ruby web server and the default server for Ruby on Rails, supporting SSL, zero-downtime rolling restarts, and a built-in request bufferer. Puma is an open-source application server and not a hosted service, so it does not expose a public REST API; integration is through configuration, Rack middleware, and the Puma control application server.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/puma.png
layout: provider
modified: '2026-05-11'
name: Puma
nav: Providers
network: true
overview: 'Puma publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Gc API, Gc Stats API, Halt API, and 8 more. Tagged areas include Web Server, Ruby, Rack, Application Server, and HTTP.


  The Puma catalog on APIs.io includes 1 Spectral governance ruleset.


  Puma''s developer surface includes authentication, documentation, and 16 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Puma API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: puma-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    - against: base
      contribution: 6.85
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 31.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.95
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.7
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 100.0
  previous_composite: 37.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/puma/puma-2026-06-20T192302.png
security:
- kind: authentication
  name: Puma Authentication
  slug: puma-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Puma Domain Security
  slug: puma-domain-security
  summary_line: TLSv1.3
slug: puma
tags:
- Web Server
- Ruby
- Rack
- Application Server
- HTTP
- Open Source
website: https://puma.io
---
