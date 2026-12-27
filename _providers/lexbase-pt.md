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
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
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
    pagination_ratio: false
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
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Lexbase Agentic Access
  operation_count: 7
  slug: lexbase-pt-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://api.lexbase.pt
  baseurl_source: declared
  description: The Diploma API from Lexbase — 1 operation(s) for diploma.
  name: Lexbase Diploma API
  slug: lexbase-pt-diploma-api
- baseURL: https://api.lexbase.pt
  baseurl_source: declared
  description: The Diplomas API from Lexbase — 1 operation(s) for diplomas.
  name: Lexbase Diplomas API
  slug: lexbase-pt-diplomas-api
- baseURL: https://api.lexbase.pt
  baseurl_source: declared
  description: The Fragment API from Lexbase — 2 operation(s) for fragment.
  name: Lexbase Fragment API
  slug: lexbase-pt-fragment-api
- baseURL: https://api.lexbase.pt
  baseurl_source: declared
  description: The Health API from Lexbase — 1 operation(s) for health.
  name: Lexbase Health API
  slug: lexbase-pt-health-api
- baseURL: https://api.lexbase.pt
  baseurl_source: declared
  description: The Search API from Lexbase — 1 operation(s) for search.
  name: Lexbase Search API
  slug: lexbase-pt-search-api
- baseURL: https://api.lexbase.pt
  baseurl_source: declared
  description: The Themes API from Lexbase — 1 operation(s) for themes.
  name: Lexbase Themes API
  slug: lexbase-pt-themes-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/lexbase-pt/capabilities/lexbase-pt-capability-edges.yml
  title: Lexbase Business Capability Map
  type: CapabilityMap
  url: capabilities/lexbase-pt-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lexbase-pt/agentic-access/lexbase-pt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lexbase-pt-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lexbase-pt/rules/lexbase-pt-rules.yml
  title: ''
  type: Spectral
  url: rules/lexbase-pt-rules.yml
- group: design
  href: https://artifacts.apis.io/lexbase-pt/json-ld/lexbase-pt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lexbase-pt-context.jsonld
- group: design
  href: https://artifacts.apis.io/lexbase-pt/vocabulary/lexbase-pt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lexbase-pt-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lexbase-pt/data-model/lexbase-pt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lexbase-pt-data-model.yml
- group: build
  href: https://artifacts.apis.io/lexbase-pt/cli/lexbase-pt-cli.yml
  title: ''
  type: CLI
  url: cli/lexbase-pt-cli.yml
- group: design
  href: https://artifacts.apis.io/lexbase-pt/errors/lexbase-pt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lexbase-pt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lexbase-pt/conformance/lexbase-pt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lexbase-pt-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lexbase-pt/llms/lexbase-pt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lexbase-pt-llms.txt
- group: agent
  href: https://artifacts.apis.io/lexbase-pt/well-known/lexbase-pt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lexbase-pt-well-known.yml
- group: other
  href: https://artifacts.apis.io/lexbase-pt/hosts/lexbase-pt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lexbase-pt-hosts.yml
- group: auth
  href: https://artifacts.apis.io/lexbase-pt/authentication/lexbase-pt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lexbase-pt-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lexbase-pt/security/lexbase-pt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lexbase-pt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lexbase.pt/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lexbase.pt/docs
- group: docs
  title: ''
  type: Documentation
  url: https://lexbase.pt/docs
- group: docs
  title: ''
  type: APIReference
  url: https://lexbase.pt/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://lexbase.pt/docs/ligar-app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lexbase.pt/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lexbase.pt/privacidade
created: '2026-11-15'
description: Lexbase provides a searchable interface to Portuguese legislation, offering access to consolidated legal texts, articles, and judicial decisions. Users can query over 70,000 consolidated diplomas, retrieve exact article wording, view historical amendments, and see official registry links. The platform integrates with AI assistants like Claude and ChatGPT, allowing automated legal research via API. It offers free plans with limited daily searches and paid options for higher usage, all hosted within the European Union, emphasizing data privacy and compliance.
image: https://lexbase.pt/og.png
json_schemas:
- name: SearchResponse
  property_count: 4
  slug: lexbase-pt-search-response
jsonld:
- class_count: 1
  name: Lexbase Pt Context
  property_count: 4
  slug: lexbase-pt-context
layout: provider
modified: '2026-11-15'
name: Lexbase
nav: Providers
network: true
overview: 'Lexbase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Diploma API, Diplomas API, Fragment API, and 3 more. Tagged areas include Legal Tech, Portuguese Law, Search, and AI Integration.


  The Lexbase catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lexbase''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, and 16 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Lexbase API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: lexbase-pt-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 39.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.73
  coverage:
    artifact_dirs: 23
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.4
    developer_ergonomics: 58.1
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/lexbase-pt/lexbase-pt-2026-12-08T224513.png
security:
- kind: authentication
  name: Lexbase Authentication
  slug: lexbase-pt-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lexbase Domain Security
  slug: lexbase-pt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lexbase-pt
tags:
- Legal Tech
- Portuguese Law
- Search
- AI Integration
website: https://lexbase.pt/
---
