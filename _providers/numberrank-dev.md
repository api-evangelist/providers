---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: numberRank Agentic Access
  operation_count: 3
  slug: numberrank-dev-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://numberrank.dev
  baseurl_source: declared
  description: The Badge API from numberRank — 1 operation(s) for badge.
  name: numberRank Badge API
  slug: numberrank-dev-badge-api
- baseURL: https://numberrank.dev
  baseurl_source: declared
  description: The Check API from numberRank — 1 operation(s) for check.
  name: numberRank Check API
  slug: numberrank-dev-check-api
- baseURL: https://numberrank.dev
  baseurl_source: declared
  description: The Directory API from numberRank — 1 operation(s) for directory.
  name: numberRank Directory API
  slug: numberrank-dev-directory-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/numberrank-dev/agentic-access/numberrank-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/numberrank-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/numberrank-dev/rules/numberrank-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/numberrank-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/numberrank-dev/json-ld/numberrank-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/numberrank-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/numberrank-dev/vocabulary/numberrank-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/numberrank-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/numberrank-dev/data-model/numberrank-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/numberrank-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/numberrank-dev/changelog/numberrank-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/numberrank-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/numberrank-dev/errors/numberrank-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/numberrank-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/numberrank-dev/conformance/numberrank-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/numberrank-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/numberrank-dev/llms/numberrank-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/numberrank-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/numberrank-dev/hosts/numberrank-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/numberrank-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/numberrank-dev/vendors/numberrank-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/numberrank-dev-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://numberrank.dev/directory/changelog
- group: auth
  href: https://artifacts.apis.io/numberrank-dev/security/numberrank-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/numberrank-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://numberrank.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://numberrank.dev/directory
- group: docs
  title: ''
  type: APIReference
  url: https://numberrank.dev/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://numberrank.dev/privacy
created: '2026-11-19'
description: NumberRank provides a free API to check whether a phone number is a VoIP or a real carrier line. It uses Twilio Lookup data to score numbers, offering a simple GET endpoint without authentication. The service helps developers and agents avoid fraud by identifying disposable VoIP numbers, supporting both US and international formats. It includes CORS support, rate limiting of 20 checks per minute per IP, and returns detailed carrier information and a confidence score.
image: https://numberrank.dev/og/default.png
json_schemas:
- name: Check
  property_count: 11
  slug: numberrank-dev-check
jsonld:
- class_count: 1
  name: Numberrank Dev Context
  property_count: 11
  slug: numberrank-dev-context
layout: provider
modified: '2026-11-19'
name: numberRank
nav: Providers
network: true
overview: 'numberRank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Badge API, Check API, and Directory API. Tagged areas include Phone, Fraud Prevention, and VoIP Detection.


  The numberRank catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  numberRank''s developer surface includes changelog, documentation, API reference, and 14 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: numberRank API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: numberrank-dev-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 31.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.92
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 48.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 55.7
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 30.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: numberRank Domain Security
  slug: numberrank-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: numberrank-dev
tags:
- Phone
- Fraud Prevention
- VoIP Detection
website: https://numberrank.dev/
---
