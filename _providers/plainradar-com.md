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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Plainradar Agentic Access
  operation_count: 1
  slug: plainradar-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://plainradar.p.rapidapi.com
  baseurl_source: declared
  description: The News API from Plainradar — 1 operation(s) for news.
  name: Plainradar News API
  slug: plainradar-com-news-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/plainradar-com/capabilities/plainradar-com-capability-edges.yml
  title: Plainradar Business Capability Map
  type: CapabilityMap
  url: capabilities/plainradar-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/plainradar-com/agentic-access/plainradar-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plainradar-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/plainradar-com/rules/plainradar-com-rules.yml
  title: ''
  type: Spectral
  url: rules/plainradar-com-rules.yml
- group: design
  href: https://artifacts.apis.io/plainradar-com/json-ld/plainradar-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plainradar-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/plainradar-com/vocabulary/plainradar-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plainradar-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/plainradar-com/data-model/plainradar-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plainradar-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/plainradar-com/errors/plainradar-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plainradar-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plainradar-com/conformance/plainradar-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plainradar-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plainradar-com/well-known/plainradar-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plainradar-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/plainradar-com/hosts/plainradar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plainradar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/plainradar-com/vendors/plainradar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plainradar-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/plainradar-com/authentication/plainradar-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plainradar-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plainradar-com/security/plainradar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plainradar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plainradar.com/
- group: docs
  title: ''
  type: APIReference
  url: https://plainradar.com/news-api
- group: company
  title: ''
  type: Blog
  url: https://plainradar.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plainradar.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plainradar.com/privacy
created: '2026-11-21'
description: 'plainradar-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://plainradar.com/static/og-image.png
json_schemas:
- name: SearchResult
  property_count: 5
  slug: plainradar-com-search-result
jsonld:
- class_count: 4
  name: Plainradar Com Context
  property_count: 22
  slug: plainradar-com-context
layout: provider
modified: '2026-11-21'
name: Plainradar
nav: Providers
network: true
overview: 'Plainradar publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: News API. Tagged areas include Topic tracking.


  The Plainradar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Plainradar''s developer surface includes authentication, API reference, engineering blog, and 15 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Plainradar API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: plainradar-com-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 31.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.57
  coverage:
    artifact_dirs: 20
    catalog_earned: 46.2
    catalog_earned_first_party: 0.0
    catalog_gap: 68.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.6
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Plainradar Authentication
  slug: plainradar-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Plainradar Domain Security
  slug: plainradar-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: plainradar-com
tags:
- Topic tracking
website: https://plainradar.com/
---
