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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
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
  score: 14.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Scry platform providing access to link collection and analysis features.
  name: Scry API
  slug: scry-api
- baseURL: https://upload.scrymore.com
  baseurl_source: declared
  description: 'Scry API as documented publicly: 48 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Scry API
  slug: scrymore-com-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/scrymore-com/rules/scrymore-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scrymore-com-rules.yml
- group: design
  href: https://artifacts.apis.io/scrymore-com/json-ld/scrymore-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scrymore-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/scrymore-com/vocabulary/scrymore-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scrymore-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scrymore-com/data-model/scrymore-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scrymore-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/scrymore-com/cli/scrymore-com-cli.yml
  title: ''
  type: CLI
  url: cli/scrymore-com-cli.yml
- group: design
  href: https://artifacts.apis.io/scrymore-com/conformance/scrymore-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scrymore-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scrymore-com/llms/scrymore-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scrymore-com-llms.txt
- group: other
  href: https://artifacts.apis.io/scrymore-com/hosts/scrymore-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scrymore-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scrymore-com/vendors/scrymore-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scrymore-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.scrymore.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.scrymore.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://blog.scrymore.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.scrymore.com/guide/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scrymore.com/
- group: auth
  href: https://artifacts.apis.io/scrymore-com/security/scrymore-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrymore-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scrymore.com/
coverage:
  checked: '2026-11-24'
  detail: Documentation pages are rendered via JavaScript with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 200
    url: https://docs.scrymore.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: 'scrymore-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: GetApiAgentRunsRunidResponse
  property_count: 6
  slug: scrymore-com-get-api-agent-runs-runid-response
- name: GetApiPairsPairidRunsResponse
  property_count: 2
  slug: scrymore-com-get-api-pairs-pairid-runs-response
- name: PostApiIssuesIdTransitionRequest
  property_count: 4
  slug: scrymore-com-post-api-issues-id-transition-request
- name: PostApiPairsPairidCandidatesDismissBulkRequest
  property_count: 5
  slug: scrymore-com-post-api-pairs-pairid-candidates-dismiss-bulk-request
- name: PostApiPairsRequest
  property_count: 11
  slug: scrymore-com-post-api-pairs-request
- name: PostExtensionsRequest
  property_count: 6
  slug: scrymore-com-post-extensions-request
jsonld:
- class_count: 17
  name: Scrymore Com Context
  property_count: 41
  slug: scrymore-com-context
layout: provider
modified: '2026-11-23'
name: Scry
nav: Providers
network: true
overview: 'Scry is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Storybook, Design Drift, and UI Component Search.


  The Scry catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scry''s developer surface includes CLI, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Scry API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: scrymore-com-rules
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 24.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.26
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 32.6
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scry Domain Security
  slug: scrymore-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scrymore-com
tags:
- Storybook
- Design Drift
- UI Component Search
website: https://scrymore.com/
---
