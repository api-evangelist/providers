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
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 22.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Squid Agentic Access
  operation_count: 15
  slug: squid-agentic-access
  summary_line: 15 operations
api_count: 1
apis:
- description: Squid provides extensive access control configuration through its squid.conf file and runtime reload capabilities. The access control system supports ACLs for IP addresses, domain names, URL patterns,
  name: Squid Access Control Configuration API
  slug: squid-access-control
- baseURL: http://localhost:3128/squid-internal-mgr
  baseurl_source: declared
  description: Cache performance metrics and counters
  name: Squid Cache Statistics API
  slug: squid-cache-statistics-api
- baseURL: http://localhost:3128/squid-internal-mgr
  baseurl_source: declared
  description: Runtime configuration and ACL information
  name: Squid Configuration API
  slug: squid-configuration-api
- baseURL: http://localhost:3128/squid-internal-mgr
  baseurl_source: declared
  description: Active connection and request management
  name: Squid Connections API
  slug: squid-connections-api
- baseURL: http://localhost:3128/squid-internal-mgr
  baseurl_source: declared
  description: Memory allocation and pool statistics
  name: Squid Memory API
  slug: squid-memory-api
- baseURL: http://localhost:3128/squid-internal-mgr
  baseurl_source: declared
  description: Cache operational commands
  name: Squid Operations API
  slug: squid-operations-api
artifact_total: 25
collections:
- collection_type: open
  name: Squid Cache Manager API
  slug: open-squid-cache-manager
- collection_type: open
  name: Squid Cache Manager Cache Statistics API
  slug: open-squid-cache-statistics-api
- collection_type: open
  name: Squid Cache Manager Cache Statistics Configuration API
  slug: open-squid-configuration-api
- collection_type: open
  name: Squid Cache Manager Cache Statistics Connections API
  slug: open-squid-connections-api
- collection_type: open
  name: Squid Cache Manager Cache Statistics Memory API
  slug: open-squid-memory-api
- collection_type: open
  name: Squid Cache Manager Cache Statistics Operations API
  slug: open-squid-operations-api
common:
- group: design
  href: https://artifacts.apis.io/squid/rules/squid-rules.yml
  title: ''
  type: Spectral
  url: rules/squid-rules.yml
- group: design
  href: https://artifacts.apis.io/squid/rules/squid-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/squid-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/squid/json-ld/squid-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/squid-context.jsonld
- group: design
  href: https://artifacts.apis.io/squid/vocabulary/squid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/squid-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/squid/errors/squid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/squid-problem-types.yml
- group: design
  href: https://artifacts.apis.io/squid/conformance/squid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/squid-conformance.yml
- group: other
  href: https://artifacts.apis.io/squid/hosts/squid-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/squid-hosts.yml
- group: operate
  title: ''
  type: Support
  url: http://www.squid-cache.org/Support/
- group: commercial
  href: https://artifacts.apis.io/squid/plans/squid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/squid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/squid/rate-limits/squid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/squid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/squid/finops/squid-finops.yml
  title: ''
  type: FinOps
  url: finops/squid-finops.yml
- group: agent
  href: https://artifacts.apis.io/squid/agentic-access/squid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/squid-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/squid/security/squid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/squid-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/squid/authentication/squid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/squid-authentication.yml
- group: company
  title: ''
  type: Website
  url: http://www.squid-cache.org/
- group: docs
  title: ''
  type: Documentation
  url: http://www.squid-cache.org/Doc/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/squid-cache
- group: operate
  title: ''
  type: ChangeLog
  url: http://www.squid-cache.org/Versions/
- group: operate
  title: ''
  type: FAQ
  url: http://wiki.squid-cache.org/SquidFaq
- group: other
  title: ''
  type: Mailing List
  url: http://www.squid-cache.org/Support/mailing-lists.html
- group: design
  title: ''
  type: JSONStructure
  url: https://raw.githubusercontent.com/api-evangelist/squid/refs/heads/main/json-structure/squid-cache-stats-structure.json
coverage:
  checked: '2026-12-21'
  detail: Documentation is provided as HTML pages without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 0
    url: http://api.squid-cache.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-27'
description: Squid is a high-performance caching and forwarding HTTP web proxy used for content caching, access control, and bandwidth management. It supports HTTP, HTTPS, FTP, and other protocols, providing caching proxy features, access control lists, SSL/TLS inspection, and web content filtering for enterprises and internet service providers.
examples:
- key_count: 4
  name: Squid Get Cache Info Example
  slug: squid-get-cache-info-example
- key_count: 4
  name: Squid Get Connections Example
  slug: squid-get-connections-example
finops:
- has_sources: false
  method: generated
  name: Squid Finops
  primary_unit: request
  service_category: API
  slug: squid-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/squid.png
json_schemas:
- name: Squid Cache Statistics
  property_count: 11
  slug: squid-cache-stats
json_structures:
- name: Squid Cache Stats Structure
  property_count: 0
  slug: squid-cache-stats-structure
jsonld:
- class_count: 28
  name: Squid Context
  property_count: 4
  slug: squid-context
layout: provider
modified: '2026-05-19'
name: Squid
nav: Providers
network: true
overview: 'Squid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Cache Statistics API, Configuration API, Connections API, and 3 more. Tagged areas include Caching Proxy, Proxy, HTTP Proxy, Web Cache, and Access Control.


  The Squid catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Squid''s developer surface includes support, authentication, documentation, changelog, FAQ, and 16 more developer resources.'
plans:
- name: Squid Plans Pricing
  plan_count: 3
  slug: squid-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: Squid Rate Limits
  slug: squid-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Squid — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: squid-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Squid API Rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 4
  slug: squid-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 35.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.43
  coverage:
    artifact_dirs: 28
    catalog_earned: 55.9
    catalog_earned_first_party: 0.0
    catalog_gap: 59.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.4
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 59.9
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 33.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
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
screenshot: https://apis.io/screenshots/squid/squid-2026-06-20T194428.png
security:
- kind: authentication
  name: Squid Authentication
  slug: squid-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Squid Domain Security
  slug: squid-domain-security
  summary_line: TLSv1.3 · DMARC
slug: squid
tags:
- Caching Proxy
- Proxy
- HTTP Proxy
- Web Cache
- Access Control
- Content Filtering
website: http://www.squid-cache.org/
---
