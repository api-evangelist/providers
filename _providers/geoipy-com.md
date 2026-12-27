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
  band: agent-ready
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
    operation_distinctiveness: na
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
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GeoIPy API Agentic Access
  operation_count: 1
  slug: geoipy-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://www.geoipy.com
  baseurl_source: declared
  description: The IPsInfo API from GeoIPy API, for ipsinfo.
  name: GeoIPy API IPs Info API
  slug: geoipy-com-ipsinfo-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/geoipy-com/agentic-access/geoipy-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/geoipy-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/geoipy-com/rules/geoipy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/geoipy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/geoipy-com/json-ld/geoipy-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/geoipy-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/geoipy-com/vocabulary/geoipy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/geoipy-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/geoipy-com/data-model/geoipy-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/geoipy-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/geoipy-com/errors/geoipy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/geoipy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/geoipy-com/conformance/geoipy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/geoipy-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/geoipy-com/hosts/geoipy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geoipy-com-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.geoipy.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.geoipy.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.geoipy.com/getting-started
- group: auth
  href: https://artifacts.apis.io/geoipy-com/authentication/geoipy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/geoipy-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/geoipy-com/security/geoipy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geoipy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.geoipy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.geoipy.com/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://www.geoipy.com/documentation
created: '2026-12-16'
description: GeoIPy provides an IP geolocation service for public IPv4 and IPv6 addresses. The API returns approximate location data, time zone, currency, and connection details for a given IP. It offers a free tier with 50,000 requests per month and paid plans for higher volume. Documentation includes authentication methods, request examples, response fields, error codes, and usage guidance. The service is intended for developers integrating location awareness into applications, forms, or analytics.
image: https://www.geoipy.com/Content/atlas-brand/geoipy-atlas-share-v1.jpg
jsonld:
- class_count: 1
  name: Geoipy Com Context
  property_count: 2
  slug: geoipy-com-context
layout: provider
modified: '2026-12-16'
name: GeoIPy API
nav: Providers
network: true
overview: 'GeoIPy API publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: IPs Info API. Tagged areas include Geolocation, IP, Developer Tools, and Free Tier.


  The GeoIPy API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GeoIPy API''s developer surface includes getting-started guide, authentication, documentation, API reference, and 12 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: GeoIPy API API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: geoipy-com-rules
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 34.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.2
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 56.4
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: GeoIPy API Authentication
  slug: geoipy-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: GeoIPy API Domain Security
  slug: geoipy-com-domain-security
  summary_line: TLSv1.2 · HSTS
slug: geoipy-com
tags:
- Geolocation
- IP
- Developer Tools
- Free Tier
website: https://www.geoipy.com/
---
