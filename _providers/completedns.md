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
  try_now: true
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
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CompleteDNS Agentic Access
  operation_count: 2
  slug: completedns-agentic-access
  summary_line: 2 operations
api_count: 2
apis:
- baseURL: https://api.completedns.com/v2
  baseurl_source: declared
  description: Nameserver and drop history for a domain
  name: CompleteDNS DNS History API
  slug: completedns-dns-history-api
- baseURL: https://api.completedns.com/v1
  baseurl_source: contract
  description: Nameserver history (legacy) for a domain
  name: CompleteDNS NS History API
  slug: completedns-ns-history-api
artifact_total: 18
collections:
- collection_type: postman
  name: CompleteDNS API v1 DNS History API
  slug: postman-completedns-dns-history-api
- collection_type: postman
  name: CompleteDNS API v1 DNS History NS History API
  slug: postman-completedns-ns-history-api
- collection_type: open
  name: CompleteDNS API v1 DNS History API
  slug: open-completedns-dns-history-api
- collection_type: open
  name: CompleteDNS API v1 DNS History NS History API
  slug: open-completedns-ns-history-api
- collection_type: open
  name: CompleteDNS API v1
  slug: open-completedns-v1
- collection_type: open
  name: CompleteDNS API v2
  slug: open-completedns-v2
common:
- group: commercial
  href: https://artifacts.apis.io/completedns/plans/completedns-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/completedns-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/completedns/rate-limits/completedns-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/completedns-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/completedns/finops/completedns-finops.yml
  title: ''
  type: FinOps
  url: finops/completedns-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.completedns.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/completedns/overview
- group: agent
  href: https://artifacts.apis.io/completedns/agentic-access/completedns-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/completedns-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/completedns/security/completedns-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/completedns-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/completedns/authentication/completedns-authentication.yml
  title: ''
  type: Authentication
  url: authentication/completedns-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://completedns.com/
- group: docs
  title: ''
  type: Documentation
  url: https://completedns.com/api/documentation/v2
- group: start
  title: ''
  type: Signup
  url: https://completedns.com/register
- group: start
  title: ''
  type: Login
  url: https://completedns.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://completedns.com/pricing
- group: operate
  title: ''
  type: Contact
  url: https://completedns.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://completedns.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://completedns.com/privacy
- group: design
  href: https://artifacts.apis.io/completedns/json-ld/completedns-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/completedns-context.jsonld
- group: docs
  href: https://artifacts.apis.io/completedns/json-schema/completedns-dns-history-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/completedns-dns-history-schema.json
created: '2025-02-09'
description: CompleteDNS is a DNS research platform that tracks nameserver modifications and domain drops, with over twenty years of history and billions of recorded changes. The CompleteDNS API exposes domain-scoped lookups that return the chronological history of nameserver changes, drop events, and parking status for a given domain. Both a current v2 API and a legacy v1 API are available, authenticated by API key.
finops:
- has_sources: false
  method: generated
  name: CompleteDNS Finops
  primary_unit: request
  service_category: API
  slug: completedns-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/completedns.png
json_schemas:
- name: CompleteDNS DNS History
  property_count: 6
  slug: completedns-dns-history
jsonld:
- class_count: 0
  name: Completedns Context
  property_count: 3
  slug: completedns-context
layout: provider
modified: '2026-05-19'
name: CompleteDNS
nav: Providers
network: true
overview: 'CompleteDNS publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: DNS History API and NS History API. Tagged areas include DNS, DNS History, Domain Intelligence, Domains, and Nameservers.


  The CompleteDNS catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  CompleteDNS''s developer surface includes authentication, developer portal, documentation, signup flow, pricing, and 13 more developer resources.'
plans:
- name: CompleteDNS Plans Pricing
  plan_count: 3
  slug: completedns-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: CompleteDNS Rate Limits
  slug: completedns-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: CompleteDNS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: completedns-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: CompleteDNS API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 5
  slug: completedns-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 36.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.74
  coverage:
    artifact_dirs: 15
    catalog_earned: 52.5
    catalog_earned_first_party: 0.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 62.4
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.7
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
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/completedns/completedns-2026-06-20T174832.png
security:
- kind: authentication
  name: CompleteDNS Authentication
  slug: completedns-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CompleteDNS Domain Security
  slug: completedns-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: completedns
tags:
- DNS
- DNS History
- Domain Intelligence
- Domains
- Nameservers
- Threat Intelligence
website: https://www.completedns.com/
---
