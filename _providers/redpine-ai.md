---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Redpine Agentic Access
  operation_count: 4
  slug: redpine-ai-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.redpine.ai
  baseurl_source: declared
  description: The search API from Redpine — 4 operation(s) for search.
  name: Redpine Search API
  slug: redpine-ai-search-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/redpine-ai/data-model/redpine-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/redpine-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/redpine-ai/agentic-access/redpine-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/redpine-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/redpine-ai/rate-limits/redpine-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/redpine-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/redpine-ai/rules/redpine-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/redpine-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/redpine-ai/vocabulary/redpine-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/redpine-ai-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.redpine.ai/
- group: design
  href: https://artifacts.apis.io/redpine-ai/errors/redpine-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/redpine-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/redpine-ai/conformance/redpine-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/redpine-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/redpine-ai/llms/redpine-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redpine-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/redpine-ai/well-known/redpine-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/redpine-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/redpine-ai/hosts/redpine-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/redpine-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/redpine-ai/vendors/redpine-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/redpine-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/redpine-ai/packages/redpine-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/redpine-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/redpine-ai/packages/redpine-ai-packages.yml
  title: ''
  type: Packages
  url: packages/redpine-ai-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.redpine.ai/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.redpine.ai/agent-get-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.redpine.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.redpine.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/redpine-ai/security/redpine-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/redpine-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/redpine-ai/security/redpine-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redpine-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redpine.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.redpine.ai
- group: commercial
  href: https://app.redpine.ai
  title: ''
  type: Pricing
  url: https://app.redpine.ai?utm_source=website
- group: operate
  title: ''
  type: Support
  url: https://www.redpine.ai/contact
created: '2026-11-23'
description: Redpine provides a licensed knowledge layer that gives AI builders and autonomous agents compliant access to premium, non‑public data across medicine, chemistry, and materials science. By offering full‑text peer‑reviewed papers and curated datasets, Redpine enables model training with high‑quality, licensed sources while ensuring compliance and data provenance.
image: https://cdn.prod.website-files.com/69dfae6b3b505f3adcdc2788/6ac6006a12918b5cc3f3c925_og2-home-science-green-v2.jpg
json_schemas:
- name: AssistedSearchRequest
  property_count: 0
  slug: redpine-ai-assisted-search-request
- name: AssistedSearchResponse
  property_count: 0
  slug: redpine-ai-assisted-search-response
- name: SearchCollectionsResponse
  property_count: 0
  slug: redpine-ai-search-collections-response
- name: SearchRequest
  property_count: 0
  slug: redpine-ai-search-request
- name: SearchResponse
  property_count: 0
  slug: redpine-ai-search-response
- name: SearchResultsPreviewResponse
  property_count: 0
  slug: redpine-ai-search-results-preview-response
layout: provider
modified: '2026-11-23'
name: Redpine
nav: Providers
network: true
overview: 'Redpine publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Search API. Tagged areas include Artificial Intelligence, Data, Licensing, Science, and Knowledge.


  The Redpine catalog on APIs.io includes 1 Spectral governance ruleset.


  Redpine''s developer surface includes changelog, getting-started guide, documentation, API reference, pricing, support, and 18 more developer resources.'
random_paper: 30
rate_limits:
- limit_count: 5
  name: Redpine Rate Limits
  slug: redpine-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Redpine API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: redpine-ai-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.77
  coverage:
    artifact_dirs: 19
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 54.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 40.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Redpine Domain Security
  slug: redpine-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Redpine Trust Center
  slug: redpine-ai-trust-center
  summary_line: SOC 2
slug: redpine-ai
tags:
- Artificial Intelligence
- Data
- Licensing
- Science
- Knowledge
website: https://redpine.ai/
---
