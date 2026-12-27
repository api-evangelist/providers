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
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Roof Cost Data Agentic Access
  operation_count: 1
  slug: roofcostdata-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://roofcostdata.com
  baseurl_source: declared
  description: Read-only connector that takes structured project facts (city and state, roof-surface area, material ID, quoted USD total, tear-off status and scope item findings) and returns a modeled USD planning r
  name: Roof Quote Checker Connector
  slug: roof-quote-checker
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/roofcostdata-com/agentic-access/roofcostdata-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/roofcostdata-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/roofcostdata-com/rules/roofcostdata-com-rules.yml
  title: ''
  type: Spectral
  url: rules/roofcostdata-com-rules.yml
- group: design
  href: https://artifacts.apis.io/roofcostdata-com/json-ld/roofcostdata-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/roofcostdata-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/roofcostdata-com/vocabulary/roofcostdata-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roofcostdata-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/roofcostdata-com/data-model/roofcostdata-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/roofcostdata-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/roofcostdata-com/conventions/roofcostdata-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/roofcostdata-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/roofcostdata-com/errors/roofcostdata-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/roofcostdata-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/roofcostdata-com/conformance/roofcostdata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roofcostdata-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roofcostdata-com/llms/roofcostdata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roofcostdata-com-llms.txt
- group: other
  href: https://artifacts.apis.io/roofcostdata-com/hosts/roofcostdata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roofcostdata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/roofcostdata-com/vendors/roofcostdata-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roofcostdata-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/roofcostdata-com/authentication/roofcostdata-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roofcostdata-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/roofcostdata-com/security/roofcostdata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roofcostdata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roofcostdata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://roofcostdata.com/connector/roof-quote-checker
- group: operate
  title: ''
  type: Support
  url: https://roofcostdata.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roofcostdata.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roofcostdata.com/terms-of-service
- group: company
  title: ''
  type: About
  url: https://roofcostdata.com/about-us
created: '2026-12-16'
description: Roof Cost Data is an independent U.S. roofing cost research site offering a roof replacement cost calculator, local roofing price pages and a roof quote checker for homeowners. It is not a roofing contractor. For approved server-to-server integrations it publishes the Roof Quote Checker Connector, a read-only API that compares structured roof replacement quote facts against modeled U.S. planning ranges and reviews written scope items, documented with an OpenAPI 3.1 description.
json_schemas:
- name: QuoteReviewInput
  property_count: 7
  slug: roofcostdata-com-quote-review-input
- name: QuoteReviewResult
  property_count: 12
  slug: roofcostdata-com-quote-review-result
jsonld:
- class_count: 3
  name: Roofcostdata Com Context
  property_count: 19
  slug: roofcostdata-com-context
layout: provider
modified: '2026-12-16'
name: Roof Cost Data
nav: Providers
network: true
overview: 'Roof Cost Data publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Roof Quote Checker Connector. Tagged areas include Company, Roofing, Home Improvement, Construction Costs, and Cost Estimation.


  The Roof Cost Data catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Roof Cost Data''s developer surface includes authentication, documentation, support, and 16 more developer resources.'
plans:
- name: Roof Cost Data Plans Pricing
  plan_count: 0
  slug: roofcostdata-com-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Roof Cost Data Rate Limits
  slug: roofcostdata-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Roof Cost Data API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: roofcostdata-com-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.19
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 25.6
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Roof Cost Data Authentication
  slug: roofcostdata-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Roof Cost Data Domain Security
  slug: roofcostdata-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: roofcostdata-com
tags:
- Company
- Roofing
- Home Improvement
- Construction Costs
- Cost Estimation
- Real Estate
website: https://roofcostdata.com/
---
