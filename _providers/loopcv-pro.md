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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: LoopCV provides an AI‑powered job application automation API documented in GitBook. It allows creating loops, managing groups, and accessing available scrapers.
  name: LoopCV API
  slug: loopcv-api
- description: LoopCV API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the provider's own document.
  name: LoopCV API
  slug: loopcv-pro-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/loopcv-pro/rules/loopcv-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/loopcv-pro-rules.yml
- group: design
  href: https://artifacts.apis.io/loopcv-pro/json-ld/loopcv-pro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/loopcv-pro-context.jsonld
- group: design
  href: https://artifacts.apis.io/loopcv-pro/vocabulary/loopcv-pro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loopcv-pro-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/loopcv-pro/data-model/loopcv-pro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loopcv-pro-data-model.yml
- group: design
  href: https://artifacts.apis.io/loopcv-pro/conformance/loopcv-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loopcv-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loopcv-pro/llms/loopcv-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loopcv-pro-llms.txt
- group: agent
  href: https://artifacts.apis.io/loopcv-pro/well-known/loopcv-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loopcv-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/loopcv-pro/hosts/loopcv-pro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/loopcv-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/loopcv-pro/vendors/loopcv-pro-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/loopcv-pro-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.loopcv.pro/terms
- group: operate
  title: ''
  type: Support
  url: https://www.loopcv.pro/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.loopcv.pro/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.loopcv.pro/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.loopcv.pro/developers
- group: company
  title: ''
  type: Blog
  url: https://blog.loopcv.pro
- group: auth
  href: https://artifacts.apis.io/loopcv-pro/security/loopcv-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loopcv-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.loopcv.pro
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.loopcv.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.loopcv.com/mcp
  - status: 200
    url: https://www.loopcv.pro/developers
  reason: partner-login
  state: gated
created: '2026-12-19'
description: LoopCV is an AI‑powered job search automation platform that automatically applies to job listings on behalf of users across major job boards such as LinkedIn, Indeed, Glassdoor and more. Founded in 2019 in Thessaloniki, Greece, it offers resume parsing, AI‑driven job matching, application tracking and analytics, serving over 50,000 job seekers worldwide.
image: https://www.loopcv.pro/og-image.png
json_schemas:
- name: GetV1JobsResponse
  property_count: 4
  slug: loopcv-pro-get-v1-jobs-response
- name: PostV1ResumeParseRequest
  property_count: 1
  slug: loopcv-pro-post-v1-resume-parse-request
- name: PostV1ResumeParseResponse
  property_count: 11
  slug: loopcv-pro-post-v1-resume-parse-response
- name: PostWebhooksLoopcvRequest
  property_count: 3
  slug: loopcv-pro-post-webhooks-loopcv-request
jsonld:
- class_count: 4
  name: Loopcv Pro Context
  property_count: 19
  slug: loopcv-pro-context
layout: provider
modified: '2026-12-19'
name: LoopCV
nav: Providers
network: true
overview: 'LoopCV is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Job Board API, Resume Parsing, Job Search, ATS Integration, and Recruiting.


  The LoopCV catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LoopCV''s developer surface includes support, pricing, engineering blog, documentation, and 14 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: LoopCV API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: loopcv-pro-rules
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 24.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.55
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 21.5
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LoopCV Domain Security
  slug: loopcv-pro-domain-security
  summary_line: TLSv1.3 · HSTS
slug: loopcv-pro
tags:
- Job Board API
- Resume Parsing
- Job Search
- ATS Integration
- Recruiting
- Career Platform
- AI Recruiting
website: https://www.loopcv.pro
---
