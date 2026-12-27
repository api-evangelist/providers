---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
  name: CoreDNS Agentic Access
  operation_count: 3
  slug: coredns-agentic-access
  summary_line: 3 operations
api_count: 2
apis:
- description: CoreDNS implements the standard DNS protocol (RFC 1035) serving both UDP and TCP queries. In Kubernetes, it resolves service names to cluster IPs, headless services to pod IPs, and supports SRV record
  name: CoreDNS DNS Interface
  slug: coredns-dns-api
- description: 'The CoreDNS plugin framework allows extending DNS server functionality through a chain of plugins defined in the Corefile configuration. External plugins can be written in Go to add custom DNS record '
  name: CoreDNS Plugin API
  slug: coredns-plugin-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Health check endpoints used by Kubernetes liveness and readiness probes to assess the operational state of the CoreDNS process.
  name: CoreDNS Health API
  slug: coredns-health-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Prometheus-compatible metrics endpoints exposing DNS query statistics, cache performance, latency histograms, and build information.
  name: CoreDNS Metrics API
  slug: coredns-metrics-api
- baseURL: http://localhost:8080
  baseurl_source: declared
  description: Readiness check endpoints that indicate whether CoreDNS plugins have finished initializing and are ready to serve DNS queries.
  name: CoreDNS Ready API
  slug: coredns-ready-api
artifact_total: 20
collections:
- collection_type: open
  name: CoreDNS Health API
  slug: open-coredns-health-api
- collection_type: open
  name: CoreDNS Health API
  slug: open-coredns-health
- collection_type: open
  name: CoreDNS Health Metrics API
  slug: open-coredns-metrics-api
- collection_type: open
  name: CoreDNS Metrics API
  slug: open-coredns-metrics
- collection_type: open
  name: CoreDNS Health Ready API
  slug: open-coredns-ready-api
common:
- group: commercial
  href: https://artifacts.apis.io/coredns/plans/coredns-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coredns-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coredns/rate-limits/coredns-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coredns-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coredns/finops/coredns-finops.yml
  title: ''
  type: FinOps
  url: finops/coredns-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/coredns/coredns/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/coredns/coredns/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/coredns/coredns/blob/master/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/coredns/coredns/blob/master/.github/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/coredns/agentic-access/coredns-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coredns-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coredns/security/coredns-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coredns-domain-security.yml
- group: docs
  href: https://artifacts.apis.io/coredns/json-schema/coredns-corefile-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/coredns-corefile-schema.json
- group: design
  href: https://artifacts.apis.io/coredns/json-ld/coredns-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coredns-context.jsonld
- group: design
  href: https://artifacts.apis.io/coredns/vocabulary/coredns-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coredns-vocabulary.yml
- group: company
  title: ''
  type: Website
  url: https://coredns.io/
- group: docs
  title: ''
  type: Documentation
  url: https://coredns.io/manual/toc/
- group: start
  title: ''
  type: GettingStarted
  url: https://coredns.io/2017/07/24/quick-start/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coredns
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/coredns/coredns
- group: build
  title: ''
  type: Plugins
  url: https://coredns.io/plugins/
- group: build
  title: ''
  type: ExternalPlugins
  url: https://coredns.io/explugins/
- group: company
  title: ''
  type: Blog
  url: https://coredns.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/coredns/coredns/releases
- group: operate
  title: ''
  type: Community
  url: https://slack.cncf.io/
- group: commercial
  title: ''
  type: License
  url: https://github.com/coredns/coredns/blob/master/LICENSE
- group: other
  title: ''
  type: CNCF
  url: https://www.cncf.io/projects/coredns/
- group: commercial
  href: https://artifacts.apis.io/coredns/terms/coredns-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coredns-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/coredns/data-license/coredns-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coredns-data-license.yml
created: '2026-03-16'
description: CoreDNS is a CNCF graduated DNS server written in Go that serves as the default DNS service for Kubernetes clusters. It is flexible and extensible through a plugin architecture, supporting DNS-based service discovery, forwarding, caching, and integration with etcd, Kubernetes, and other backends. CoreDNS can serve as an authoritative DNS server or a recursive resolver, with HTTP plugins exposing health, readiness, and Prometheus metrics endpoints for Kubernetes operations.
finops:
- has_sources: true
  method: generated
  name: CoreDNS Finops
  primary_unit: ''
  service_category: Open Source DNS
  slug: coredns-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coredns.png
json_schemas:
- name: CoreDNS Corefile Configuration
  property_count: 1
  slug: coredns-corefile
jsonld:
- class_count: 0
  name: Coredns Context
  property_count: 8
  slug: coredns-context
layout: provider
modified: '2026-05-19'
name: CoreDNS
nav: Providers
network: true
overview: 'CoreDNS publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Health API, Metrics API, Ready API, and 2 more. Tagged areas include Apache 2.0, Cloud-Native, CNCF, DNS, and Go.


  The CoreDNS catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  CoreDNS''s developer surface includes documentation, getting-started guide, engineering blog, changelog, and 22 more developer resources.'
plans:
- name: CoreDNS Plans Pricing
  plan_count: 1
  slug: coredns-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: CoreDNS Rate Limits
  slug: coredns-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: CoreDNS — health rules
  rule_count: 8
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 2
  slug: coredns-health-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: CoreDNS — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: coredns-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: CoreDNS — metrics rules
  rule_count: 8
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 2
  slug: coredns-metrics-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: 6.43
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 35.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.52
  coverage:
    artifact_dirs: 22
    catalog_earned: 51.0
    catalog_earned_first_party: 0.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 27.3
    contract_quality: 51.7
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 100.0
  previous_composite: 41.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/coredns/coredns-2026-06-20T175025.png
security:
- kind: domain-security
  name: CoreDNS Domain Security
  slug: coredns-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: coredns
tags:
- Apache 2.0
- Cloud-Native
- CNCF
- DNS
- Go
- Graduated
- Kubernetes
- Networking
- Open Source
- Plugins
- Prometheus
- Service Discovery
website: https://coredns.io/
---
