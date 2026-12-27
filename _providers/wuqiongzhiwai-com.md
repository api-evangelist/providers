---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://gate.wuqiongzhiwai.com
  baseurl_source: declared
  description: Wuqiongzhiwai llms.txt Validator API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: Wuqiongzhiwai llms.txt Validator API
  slug: wuqiongzhiwai-com-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/wuqiongzhiwai-com/plans/wuqiongzhiwai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wuqiongzhiwai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wuqiongzhiwai-com/rules/wuqiongzhiwai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wuqiongzhiwai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wuqiongzhiwai-com/json-ld/wuqiongzhiwai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wuqiongzhiwai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wuqiongzhiwai-com/vocabulary/wuqiongzhiwai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wuqiongzhiwai-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wuqiongzhiwai-com/data-model/wuqiongzhiwai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wuqiongzhiwai-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/wuqiongzhiwai-com/changelog/wuqiongzhiwai-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wuqiongzhiwai-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/wuqiongzhiwai-com/conformance/wuqiongzhiwai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wuqiongzhiwai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wuqiongzhiwai-com/llms/wuqiongzhiwai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wuqiongzhiwai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/wuqiongzhiwai-com/hosts/wuqiongzhiwai-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wuqiongzhiwai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wuqiongzhiwai-com/vendors/wuqiongzhiwai-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wuqiongzhiwai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gate.wuqiongzhiwai.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://gate.wuqiongzhiwai.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://gate.wuqiongzhiwai.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://gate.wuqiongzhiwai.com/blog/honest-funnel
- group: auth
  href: https://artifacts.apis.io/wuqiongzhiwai-com/security/wuqiongzhiwai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wuqiongzhiwai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gate.wuqiongzhiwai.com/llms-check
- group: docs
  title: ''
  type: Documentation
  url: https://gate.wuqiongzhiwai.com/llms-check
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gate.wuqiongzhiwai.com/privacy.html
coverage:
  checked: '2026-12-21'
  detail: Documentation is readable HTML but provides no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://gate.wuqiongzhiwai.com/llms-check
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Wuqiongzhiwai llms.txt Validator provides a free, keyless online service to generate, check, and validate llms.txt files. The tool ensures spec compliance, AI crawler access, line diagnostics, sitemap generation, and scoring out of 100. No sign‑up or payment is required, and the site offers additional free checks for JSON‑LD, FAQPage schema, and meta‑tag generation.
image: https://gate.wuqiongzhiwai.com/og-image.png
json_schemas:
- name: PostApiV1LlmsValidateRequest
  property_count: 1
  slug: wuqiongzhiwai-com-post-api-v1-llms-validate-request
- name: PostApiV1LlmsValidateResponse
  property_count: 4
  slug: wuqiongzhiwai-com-post-api-v1-llms-validate-response
jsonld:
- class_count: 2
  name: Wuqiongzhiwai Com Context
  property_count: 5
  slug: wuqiongzhiwai-com-context
layout: provider
modified: '2026-12-21'
name: Wuqiongzhiwai llms.txt Validator
nav: Providers
network: true
overview: 'Wuqiongzhiwai llms.txt Validator is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include llms.txt, Validator, AI-crawler, and Compliance.


  The Wuqiongzhiwai llms.txt Validator catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wuqiongzhiwai llms.txt Validator''s developer surface includes changelog, pricing, engineering blog, documentation, and 14 more developer resources.'
plans:
- name: Wuqiongzhiwai llms.txt Validator Plans Pricing
  plan_count: 2
  slug: wuqiongzhiwai-com-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Wuqiongzhiwai llms.txt Validator API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: wuqiongzhiwai-com-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 27.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.12
  coverage:
    artifact_dirs: 18
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wuqiongzhiwai llms.txt Validator Domain Security
  slug: wuqiongzhiwai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wuqiongzhiwai-com
tags:
- llms.txt
- Validator
- AI-crawler
- Compliance
website: https://gate.wuqiongzhiwai.com/llms-check
---
