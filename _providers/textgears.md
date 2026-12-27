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
  band: agent-ready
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: TextGears Agentic Access
  operation_count: 20
  slug: textgears-agentic-access
  summary_line: 20 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.textgears.com
  baseurl_source: declared
  conformant_ops: 2
  description: Account usage and quota management
  name: TextGears Account API
  slug: textgears-account-api
- baseURL: https://api.textgears.com
  baseurl_source: declared
  description: Custom dictionary management
  name: TextGears Dictionaries API
  slug: textgears-dictionaries-api
- baseURL: https://api.textgears.com
  baseurl_source: declared
  description: Custom exception (whitelist) management
  name: TextGears Exceptions API
  slug: textgears-exceptions-api
- baseURL: https://api.textgears.com
  baseurl_source: declared
  description: Grammar and spelling error detection and correction
  name: TextGears Grammar API
  slug: textgears-grammar-api
- baseURL: https://api.textgears.com
  baseurl_source: declared
  description: Language detection
  name: TextGears Language API
  slug: textgears-language-api
- baseURL: https://api.textgears.com
  baseurl_source: declared
  description: Text readability scoring and analysis
  name: TextGears Readability API
  slug: textgears-readability-api
- baseURL: https://api.textgears.com
  baseurl_source: declared
  description: Text summarization and keyword extraction
  name: TextGears Summarization API
  slug: textgears-summarization-api
artifact_total: 30
collections:
- collection_type: open
  name: TextGears Account API
  slug: open-textgears-account-api
- collection_type: open
  name: TextGears Account Dictionaries API
  slug: open-textgears-dictionaries-api
- collection_type: open
  name: TextGears Account Exceptions API
  slug: open-textgears-exceptions-api
- collection_type: open
  name: TextGears Account Grammar API
  slug: open-textgears-grammar-api
- collection_type: open
  name: TextGears Account Language API
  slug: open-textgears-language-api
- collection_type: open
  name: TextGears Account Readability API
  slug: open-textgears-readability-api
- collection_type: open
  name: TextGears Account Summarization API
  slug: open-textgears-summarization-api
common:
- group: agent
  href: https://artifacts.apis.io/textgears/agentic-access/textgears-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/textgears-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/textgears/security/textgears-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/textgears-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/textgears/authentication/textgears-authentication.yml
  title: ''
  type: Authentication
  url: authentication/textgears-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://textgears.com
- group: docs
  title: ''
  type: Documentation
  url: https://textgears.com/api
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/textgears
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/textgears
- group: commercial
  title: ''
  type: Pricing
  url: https://textgears.com/#pricing
- group: other
  title: ''
  type: X
  url: https://x.com/textgears
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/textgears/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/textgears/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/textgears/refs/heads/main/finops/finops.yml
created: '2026-06-13'
description: TextGears is a grammar checking and text analysis REST API providing spelling corrections, grammar error detection, readability scoring, language detection, and text summarization across 11 languages. The service processes over 10.8 million API requests daily and offers distributed infrastructure across Estonia, Singapore, and the United States for low-latency access.
examples:
- key_count: 2
  name: Detect Language
  slug: detect-language
- key_count: 2
  name: Grammar Check
  slug: grammar-check
- key_count: 2
  name: Readability
  slug: readability
- key_count: 2
  name: Spelling Check
  slug: spelling-check
- key_count: 2
  name: Summarize
  slug: summarize
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/textgears.png
json_schemas:
- name: Language Detection Response
  property_count: 2
  slug: detect-response
- name: Grammar Check Request
  property_count: 7
  slug: grammar-request
- name: Grammar Check Response
  property_count: 4
  slug: grammar-response
jsonld:
- class_count: 0
  name: Textgears Context
  property_count: 0
  slug: textgears
layout: provider
modified: '2026-06-13'
name: TextGears
nav: Providers
network: true
overview: 'TextGears publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Dictionaries API, Exceptions API, and 4 more. Tagged areas include Grammar, Spelling, Text Analysis, Readability, and Natural Language Processing.


  The TextGears catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TextGears'' developer surface includes authentication, documentation, pricing, and 9 more developer resources.'
plans:
- name: Plans
  plan_count: 4
  slug: plans
random_paper: 23
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TextGears — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: textgears-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.48
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.3
    catalog_earned_first_party: 0.0
    catalog_gap: 66.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 9.8
    contract_quality: 60.2
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 28.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/textgears/textgears-2026-06-20T195206.png
security:
- kind: authentication
  name: TextGears Authentication
  slug: textgears-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: TextGears Domain Security
  slug: textgears-domain-security
  summary_line: TLSv1.2
slug: textgears
tags:
- Grammar
- Spelling
- Text Analysis
- Readability
- Natural Language Processing
- Text Summarization
- Language Detection
website: https://textgears.com
---
