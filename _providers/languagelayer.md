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
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: languagelayer Agentic Access
  operation_count: 2
  slug: languagelayer-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://apilayer.net/api
  baseurl_source: declared
  description: The Batch API from languagelayer — 1 operation(s) for batch.
  name: languagelayer Batch API
  slug: languagelayer-batch-api
- baseURL: https://apilayer.net/api
  baseurl_source: declared
  description: The Detect API from languagelayer — 1 operation(s) for detect.
  name: languagelayer Detect API
  slug: languagelayer-detect-api
artifact_total: 16
collections:
- collection_type: open
  name: languagelayer Batch API
  slug: open-languagelayer-batch-api
- collection_type: open
  name: languagelayer Batch Detect API
  slug: open-languagelayer-detect-api
common:
- group: agent
  href: https://artifacts.apis.io/languagelayer/agentic-access/languagelayer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/languagelayer-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/languagelayer/security/languagelayer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/languagelayer-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/languagelayer/authentication/languagelayer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/languagelayer-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://languagelayer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://languagelayer.com/documentation
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/apilayer
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apilayer/
- group: company
  title: ''
  type: Blog
  url: https://blog.apilayer.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://languagelayer.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://languagelayer.com/api-status
- group: other
  title: ''
  type: X
  url: https://x.com/apilayernet
- group: commercial
  href: https://artifacts.apis.io/languagelayer/plans/languagelayer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/languagelayer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/languagelayer/rate-limits/languagelayer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/languagelayer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/languagelayer/finops/languagelayer-finops.yml
  title: ''
  type: FinOps
  url: finops/languagelayer-finops.yml
created: '2026-06-13'
description: Language detection REST API that identifies 173 languages and accents from text with confidence scores, character usage statistics, and batch processing support, powered by an AI-based detection algorithm via the APILayer platform.
examples:
- key_count: 4
  name: Batch Detect
  slug: batch-detect
- key_count: 4
  name: Detect English
  slug: detect-english
finops:
- has_sources: false
  method: generated
  name: languagelayer Finops
  primary_unit: ''
  service_category: ''
  slug: languagelayer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/languagelayer.png
json_schemas:
- name: DetectResponse
  property_count: 3
  slug: detect-response
- name: LanguageResult
  property_count: 5
  slug: language-result
jsonld:
- class_count: 0
  name: Languagelayer Context
  property_count: 0
  slug: languagelayer
layout: provider
modified: '2026-06-13'
name: languagelayer
nav: Providers
network: true
overview: 'languagelayer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Batch API and Detect API. Tagged areas include Language Detection, Natural Language Processing, Text Analysis, Machine Learning, and Artificial Intelligence.


  The languagelayer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  languagelayer''s developer surface includes authentication, documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: languagelayer Plans Pricing
  plan_count: 4
  slug: languagelayer-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: languagelayer Rate Limits
  slug: languagelayer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: languagelayer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: languagelayer-jsonschema-spectral-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.58
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.3
    catalog_earned_first_party: 0.0
    catalog_gap: 66.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 59.0
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 32.6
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
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/languagelayer/languagelayer-2026-06-20T184308.png
security:
- kind: authentication
  name: languagelayer Authentication
  slug: languagelayer-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: languagelayer Domain Security
  slug: languagelayer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: languagelayer
tags:
- Language Detection
- Natural Language Processing
- Text Analysis
- Machine Learning
- Artificial Intelligence
website: https://languagelayer.com/
---
