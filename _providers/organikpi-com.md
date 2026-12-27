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
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Pay-per-call API for AI search visibility.
  name: OrganiKPI AI Search API
  slug: organikpi-ai-search-api
- baseURL: https://api.organikpi.com
  baseurl_source: declared
  description: 'Pay-per-call API for AI search visibility. Payment is x402 in USDC on Base: call the endpoint, receive HTTP 402 with payment requirements, pay, retry with the payment header. No account or API key. Re'
  name: OrganiKPI AI Search API API
  slug: organikpi-ai-search-api-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/organikpi-com/rules/organikpi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/organikpi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/organikpi-com/json-ld/organikpi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/organikpi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/organikpi-com/vocabulary/organikpi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/organikpi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/organikpi-com/data-model/organikpi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/organikpi-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/organikpi-com/security/organikpi-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/organikpi-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/organikpi-com/errors/organikpi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/organikpi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/organikpi-com/conformance/organikpi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/organikpi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/organikpi-com/llms/organikpi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/organikpi-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/organikpi-com/well-known/organikpi-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/organikpi-com-security.txt
- group: agent
  href: https://artifacts.apis.io/organikpi-com/well-known/organikpi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/organikpi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/organikpi-com/hosts/organikpi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/organikpi-com-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://organikpi.com/blog/
- group: auth
  href: https://artifacts.apis.io/organikpi-com/security/organikpi-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/organikpi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/organikpi-com/security/organikpi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/organikpi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://organikpi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.organikpi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.organikpi.com/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://organikpi.com/privacy-policy/
created: '2026-11-20'
description: OrganiKPI is a one‑person practice delivering AI‑first marketing intelligence. It measures how large language models like ChatGPT, Google AI Mode, and Perplexity cite information, tracks SEO and GEO data, and publishes open‑source tools for SEO and AI search. The site offers tools, blogs, and research on AI‑driven search, with over 150k AI citations analyzed and dozens of open‑source trackers.
image: https://organikpi.com/wp-content/uploads/2026/05/organikpi-og-1.jpg
json_schemas:
- name: Audit
  property_count: 5
  slug: organikpi-com-audit
- name: CitationsRequest
  property_count: 5
  slug: organikpi-com-citations-request
- name: JobResult
  property_count: 8
  slug: organikpi-com-job-result
- name: JobStarted
  property_count: 4
  slug: organikpi-com-job-started
jsonld:
- class_count: 5
  name: Organikpi Com Context
  property_count: 30
  slug: organikpi-com-context
layout: provider
modified: '2026-11-20'
name: OrganiKPI
nav: Providers
network: true
overview: 'OrganiKPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including AI Search API API, and 1 more. Tagged areas include Marketing Intelligence, SEO, and Open Source Tools.


  The OrganiKPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OrganiKPI''s developer surface includes engineering blog, documentation, API reference, and 15 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: OrganiKPI API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: organikpi-com-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.45
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 57.5
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 31.5
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: OrganiKPI Domain Security
  slug: organikpi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OrganiKPI Vulnerability Disclosure
  slug: organikpi-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: organikpi-com
tags:
- Marketing Intelligence
- SEO
- Open Source Tools
website: https://organikpi.com/
---
