---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: ARVX Agentic Access
  operation_count: 2
  slug: arvx-ai-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.arvx.ai
  baseurl_source: declared
  description: The Readings API from ARVX — 1 operation(s) for readings.
  name: ARVX Readings API
  slug: arvx-ai-readings-api
- baseURL: https://api.arvx.ai
  baseurl_source: declared
  description: The Records API from ARVX — 1 operation(s) for records.
  name: ARVX Records API
  slug: arvx-ai-records-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/arvx-ai/agentic-access/arvx-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arvx-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/arvx-ai/plans/arvx-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arvx-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/arvx-ai/rules/arvx-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/arvx-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/arvx-ai/json-ld/arvx-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arvx-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/arvx-ai/vocabulary/arvx-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arvx-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/arvx-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/arvx-ai/data-model/arvx-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arvx-ai-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://developer.arvx.ai/terms
- group: auth
  href: https://artifacts.apis.io/arvx-ai/authentication/arvx-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arvx-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/arvx-ai/errors/arvx-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arvx-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arvx-ai/conformance/arvx-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arvx-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arvx-ai/llms/arvx-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arvx-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/arvx-ai/well-known/arvx-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arvx-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/arvx-ai/well-known/arvx-ai-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arvx-ai-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/arvx-ai/well-known/arvx-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arvx-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/arvx-ai/hosts/arvx-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arvx-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/arvx-ai/vendors/arvx-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arvx-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.arvx.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://arvx.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.arvx.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.arvx.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.arvx.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.arvx.ai/
- group: auth
  href: https://artifacts.apis.io/arvx-ai/security/arvx-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arvx-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arvx-ai/security/arvx-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arvx-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arvx.ai/
- group: commercial
  href: https://artifacts.apis.io/arvx-ai/terms/arvx-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arvx-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arvx-ai/privacy/arvx-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arvx-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arvx-ai/eligibility/arvx-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arvx-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arvx-ai/ai-preferences/arvx-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arvx-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arvx-ai/data-license/arvx-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arvx-ai-data-license.yml
created: '2026-11-01'
description: 'arvx-ai is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
finops:
- has_sources: true
  method: derived
  name: ARVX Finops
  primary_unit: ''
  service_category: ''
  slug: arvx-ai-finops
  template: true
json_schemas:
- name: ReadingRequest
  property_count: 4
  slug: arvx-ai-reading-request
- name: Reading
  property_count: 9
  slug: arvx-ai-reading
jsonld:
- class_count: 9
  name: Arvx Ai Context
  property_count: 28
  slug: arvx-ai-context
layout: provider
modified: '2026-11-01'
name: ARVX
nav: Providers
network: true
overview: 'ARVX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Readings API and Records API. Tagged areas include Company.


  The ARVX catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ARVX''s developer surface includes authentication, support, pricing, getting-started guide, API reference, and 26 more developer resources.'
plans:
- name: ARVX Plans Pricing
  plan_count: 1
  slug: arvx-ai-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: ARVX Rate Limits
  slug: arvx-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: ARVX API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: arvx-ai-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 15.1
      score: 30.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.84
  coverage:
    artifact_dirs: 43
    catalog_earned: 58.8
    catalog_earned_first_party: 8.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 73.8
    developer_ergonomics: 41.2
    discoverability: 62.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/arvx-ai/arvx-ai-2026-12-08T192908.png
security:
- kind: authentication
  name: ARVX Authentication
  slug: arvx-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ARVX Domain Security
  slug: arvx-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ARVX Vulnerability Disclosure
  slug: arvx-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: record-summary
  slug: arvx-ai-record-summary
  url: https://artifacts.apis.io/arvx-ai/skills/arvx-ai-record-summary.md
- name: two-person-fit
  slug: arvx-ai-two-person-fit
  url: https://artifacts.apis.io/arvx-ai/skills/arvx-ai-two-person-fit.md
slug: arvx-ai
tags:
- Company
website: https://arvx.ai/
---
