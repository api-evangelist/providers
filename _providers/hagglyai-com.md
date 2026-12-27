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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API providing comparison data for AI service endpoints. Free, no‑key access.
  name: Hagglyai API
  slug: hagglyai-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/hagglyai-com/rules/hagglyai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hagglyai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hagglyai-com/json-ld/hagglyai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hagglyai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hagglyai-com/vocabulary/hagglyai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hagglyai-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hagglyai-com/conformance/hagglyai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hagglyai-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/hagglyai-com/data-model/hagglyai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hagglyai-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/hagglyai-com/security/hagglyai-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hagglyai-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/hagglyai-com/errors/hagglyai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hagglyai-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/hagglyai-com/llms/hagglyai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hagglyai-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/hagglyai-com/well-known/hagglyai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hagglyai-com-security.txt
- group: agent
  href: https://artifacts.apis.io/hagglyai-com/well-known/hagglyai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hagglyai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hagglyai-com/hosts/hagglyai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hagglyai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hagglyai-com/vendors/hagglyai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hagglyai-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://hagglyai.com/compare/news
- group: auth
  href: https://artifacts.apis.io/hagglyai-com/security/hagglyai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hagglyai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hagglyai-com/security/hagglyai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hagglyai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hagglyai.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hagglyai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hagglyai.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://hagglyai.com/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://hagglyai.com/openapi.json
created: '2026-11-10'
description: HagglyAI provides an index of paid API endpoints for AI agents, allowing users to compare pricing, reliability, and usage metrics across a wide range of services. The platform offers a free, no‑key public API and an MCP server to query category data, helping developers select cost‑effective APIs for tasks such as captcha solving, crypto price lookup, messaging, travel searches, job listings, LLM inference, and more. It operates without requiring accounts, emphasizing transparency and ease of integration for AI agents and developers.
image: https://hagglyai.com/images/og-image.png
jsonld:
- class_count: 6
  name: Hagglyai Com Context
  property_count: 49
  slug: hagglyai-com-context
layout: provider
modified: '2026-11-10'
name: HagglyAI
nav: Providers
network: true
overview: 'HagglyAI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Index, Pricing, and Comparison.


  The HagglyAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HagglyAI''s developer surface includes documentation, API reference, and 18 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: HagglyAI API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: hagglyai-com-rules
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 23.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.92
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 17.5
    developer_ergonomics: 16.3
    discoverability: 85.7
    operational_transparency: 9.5
  previous_composite: 24.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/hagglyai-com/hagglyai-com-2026-12-08T213728.png
security:
- kind: domain-security
  name: HagglyAI Domain Security
  slug: hagglyai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HagglyAI Vulnerability Disclosure
  slug: hagglyai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hagglyai-com
tags:
- Company
- Artificial Intelligence
- Index
- Pricing
- Comparison
website: https://hagglyai.com/
---
