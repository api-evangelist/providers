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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: External API for FuseApp eligibility checking and patient management.
  name: FuseApp External API
  slug: fuseapp-external-api
- baseURL: https://app.fuseinsight.com
  baseurl_source: declared
  description: External API for FuseApp eligibility checking and patient management.
  name: FuseApp External API Openapi API
  slug: fuseapp-external-api-openapi-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/fuseinsight-com/rules/fuseinsight-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fuseinsight-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fuseinsight-com/json-ld/fuseinsight-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fuseinsight-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fuseinsight-com/vocabulary/fuseinsight-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fuseinsight-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fuseinsight-com/conformance/fuseinsight-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fuseinsight-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/fuseinsight-com/plans/fuseinsight-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fuseinsight-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fuseinsight-com/data-model/fuseinsight-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fuseinsight-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/fuseinsight-com/errors/fuseinsight-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fuseinsight-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/fuseinsight-com/llms/fuseinsight-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fuseinsight-com-llms.txt
- group: other
  href: https://artifacts.apis.io/fuseinsight-com/hosts/fuseinsight-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fuseinsight-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fuseinsight-com/vendors/fuseinsight-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fuseinsight-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fuseinsight.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fuseinsight.com/privacy-policy/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fuseinsight.com/guides/
- group: company
  title: ''
  type: Blog
  url: https://www.fuseinsight.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://app.fuseinsight.com/api-docs
- group: auth
  href: https://artifacts.apis.io/fuseinsight-com/security/fuseinsight-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fuseinsight-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fuseinsight.com
created: '2026-12-16'
description: Fuse is a healthcare revenue-cycle automation platform that streamlines insurance verification, patient intake, cost estimation, billing, collections, claims submission, and revenue analytics for medical practices. It provides APIs for eligibility verification, CPT‑level benefits verification, patient cost estimates, and revenue intelligence, helping owners, RCM leaders, and CFOs improve cash flow and operational efficiency.
image: https://cdn.prod.website-files.com/677d2dbb3b991ca96fae5439/692016c154b5303928cbc3f9_fuse-open-grap.webp
json_schemas:
- name: CreateEligibilityCheckResult
  property_count: 6
  slug: fuseinsight-com-create-eligibility-check-result
- name: EligibilityCheckSummary
  property_count: 13
  slug: fuseinsight-com-eligibility-check-summary
- name: EligibilityCheckWebhookPayload
  property_count: 4
  slug: fuseinsight-com-eligibility-check-webhook-payload
- name: OAuthTokenRequest
  property_count: 3
  slug: fuseinsight-com-oauth-token-request
- name: OAuthTokenResponse
  property_count: 4
  slug: fuseinsight-com-oauth-token-response
- name: PayerSearchResult
  property_count: 5
  slug: fuseinsight-com-payer-search-result
jsonld:
- class_count: 34
  name: Fuseinsight Com Context
  property_count: 123
  slug: fuseinsight-com-context
layout: provider
modified: '2026-12-16'
name: Fuse
nav: Providers
network: true
overview: 'Fuse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including FuseApp External API Openapi API, and 1 more. Tagged areas include Company, Healthcare, Revenue Cycle, and Automation.


  The Fuse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fuse''s developer surface includes documentation, engineering blog, API reference, and 14 more developer resources.'
plans:
- name: Fuse Plans Pricing
  plan_count: 1
  slug: fuseinsight-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Fuse API Rules
  rule_count: 56
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 8
  slug: fuseinsight-com-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 12.1
      score: 11.9
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 34.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.93
  coverage:
    artifact_dirs: 19
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 38.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
security:
- kind: domain-security
  name: Fuse Domain Security
  slug: fuseinsight-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fuseinsight-com
tags:
- Company
- Healthcare
- Revenue Cycle
- Automation
website: https://www.fuseinsight.com
---
