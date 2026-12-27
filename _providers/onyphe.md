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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: ONYPHE Agentic Access
  operation_count: 4
  slug: onyphe-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.onyphe.io/api/v2
  baseurl_source: declared
  description: Attack Surface Discovery pivot queries (distinct field values).
  name: ONYPHE ASD API
  slug: onyphe-asd-api
- baseURL: https://www.onyphe.io/api/v2
  baseurl_source: declared
  description: Bulk OQL over an asset inventory, category in the URL.
  name: ONYPHE Discovery API
  slug: onyphe-discovery-api
- baseURL: https://www.onyphe.io/api/v2
  baseurl_source: declared
  description: Streamed NDJSON export of a complete population.
  name: ONYPHE Export API
  slug: onyphe-export-api
- baseURL: https://www.onyphe.io/api/v2
  baseurl_source: declared
  description: Paged OQL search, up to 10,000 results.
  name: ONYPHE Search API
  slug: onyphe-search-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/onyphe/capabilities/onyphe-capability-edges.yml
  title: ONYPHE Business Capability Map
  type: CapabilityMap
  url: capabilities/onyphe-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/onyphe/agentic-access/onyphe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onyphe-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/onyphe/rules/onyphe-rules.yml
  title: ''
  type: Spectral
  url: rules/onyphe-rules.yml
- group: design
  href: https://artifacts.apis.io/onyphe/json-ld/onyphe-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/onyphe-context.jsonld
- group: design
  href: https://artifacts.apis.io/onyphe/vocabulary/onyphe-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/onyphe-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/onyphe/data-model/onyphe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onyphe-data-model.yml
- group: build
  href: https://artifacts.apis.io/onyphe/cli/onyphe-cli.yml
  title: ''
  type: CLI
  url: cli/onyphe-cli.yml
- group: auth
  href: https://artifacts.apis.io/onyphe/security/onyphe-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/onyphe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/onyphe/authentication/onyphe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onyphe-authentication.yml
- group: design
  href: https://artifacts.apis.io/onyphe/errors/onyphe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onyphe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/onyphe/conformance/onyphe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onyphe-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onyphe/llms/onyphe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onyphe-llms.txt
- group: auth
  href: https://artifacts.apis.io/onyphe/well-known/onyphe-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onyphe-www-security.txt
- group: auth
  href: https://artifacts.apis.io/onyphe/well-known/onyphe-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onyphe-security.txt
- group: auth
  href: https://artifacts.apis.io/onyphe/well-known/onyphe-search-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onyphe-search-security.txt
- group: agent
  href: https://artifacts.apis.io/onyphe/well-known/onyphe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onyphe-well-known.yml
- group: other
  href: https://artifacts.apis.io/onyphe/hosts/onyphe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onyphe-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onyphe.com/privacy-policy.html
- group: auth
  href: https://artifacts.apis.io/onyphe/security/onyphe-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onyphe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/onyphe/security/onyphe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onyphe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onyphe.com/
- group: docs
  title: ''
  type: Documentation
  url: https://search.onyphe.io/docs
- group: company
  title: ''
  type: Blog
  url: https://blog.onyphe.io
- group: start
  title: ''
  type: GettingStarted
  url: https://search.onyphe.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://search.onyphe.io/docs
created: '2026-11-16'
description: ONYPHE provides big data cyber defense solutions, offering attack surface management, cyber threat intelligence, and continuous asset tracking. Their platform scans the entire Internet weekly, delivering up-to-date exposure data, historical coverage, and actionable alerts for organizations to mitigate risks before exploitation. ONYPHE serves governments, security teams, and enterprises with scalable, affordable plans and comprehensive threat intelligence services.
json_schemas:
- name: CtiscanDocument
  property_count: 18
  slug: onyphe-ctiscan-document
- name: DatascanDocument
  property_count: 29
  slug: onyphe-datascan-document
- name: KeepaliveLine
  property_count: 3
  slug: onyphe-keepalive-line
- name: PivotQueryRequest
  property_count: 6
  slug: onyphe-pivot-query-request
- name: PivotQueryResponse
  property_count: 5
  slug: onyphe-pivot-query-response
- name: SearchResponse
  property_count: 11
  slug: onyphe-search-response
jsonld:
- class_count: 7
  name: Onyphe Context
  property_count: 56
  slug: onyphe-context
layout: provider
modified: '2026-11-16'
name: ONYPHE
nav: Providers
network: true
overview: 'ONYPHE publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including ASD API, Discovery API, Export API, and 1 more. Tagged areas include Attack Surface Management, Threat Intelligence, Internet Scanning, Passive DNS, and Vulnerability Data.


  The ONYPHE catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ONYPHE''s developer surface includes CLI, authentication, documentation, engineering blog, getting-started guide, API reference, and 19 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: ONYPHE API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: onyphe-rules
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.32
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 51.2
    discoverability: 80.4
    operational_transparency: 9.5
  previous_composite: 43.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ONYPHE Authentication
  slug: onyphe-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ONYPHE Domain Security
  slug: onyphe-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ONYPHE Vulnerability Disclosure
  slug: onyphe-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: onyphe
tags:
- Attack Surface Management
- Threat Intelligence
- Internet Scanning
- Passive DNS
- Vulnerability Data
website: https://onyphe.com/
---
