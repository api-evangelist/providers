---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Zephira Agentic Access
  operation_count: 11
  slug: zephira-ai-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- baseURL: https://dashboard.zephira.ai/api/v2
  baseurl_source: declared
  description: The Company identity API from Zephira, for company identity.
  name: Zephira Company identity API
  slug: zephira-ai-company-identity-api
- baseURL: https://dashboard.zephira.ai/api/v2
  baseurl_source: declared
  description: The Complete profile API from Zephira, for complete profile.
  name: Zephira Complete profile API
  slug: zephira-ai-complete-profile-api
- baseURL: https://dashboard.zephira.ai/api/v2
  baseurl_source: declared
  description: The Financials API from Zephira, for financials.
  name: Zephira Financials API
  slug: zephira-ai-financials-api
- baseURL: https://dashboard.zephira.ai/api/v2
  baseurl_source: declared
  description: The People & ownership API from Zephira, for people & ownership.
  name: Zephira People & ownership API
  slug: zephira-ai-people-ownership-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/zephira-ai/capabilities/zephira-ai-capability-edges.yml
  title: Zephira Business Capability Map
  type: CapabilityMap
  url: capabilities/zephira-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zephira-ai/agentic-access/zephira-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zephira-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/zephira-ai/plans/zephira-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zephira-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zephira-ai/rules/zephira-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/zephira-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/zephira-ai/json-ld/zephira-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zephira-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/zephira-ai/vocabulary/zephira-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zephira-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zephira-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zephira-ai/data-model/zephira-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zephira-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/zephira-ai/errors/zephira-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zephira-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zephira-ai/conformance/zephira-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zephira-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zephira-ai/llms/zephira-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zephira-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/zephira-ai/well-known/zephira-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zephira-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/zephira-ai/hosts/zephira-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zephira-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/zephira-ai/vendors/zephira-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zephira-ai-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.zephira.ai/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://zephira.ai/solutions/supplier-vendor-onboarding/
- group: auth
  href: https://artifacts.apis.io/zephira-ai/authentication/zephira-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zephira-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zephira-ai/security/zephira-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zephira-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zephira.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://zephira.ai/developers/mcp/
- group: docs
  title: ''
  type: Documentation
  url: https://zephira.ai/api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://dashboard.zephira.ai/api-docs#overview
- group: commercial
  title: ''
  type: Pricing
  url: https://zephira.ai/price/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zephira.ai/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zephira.ai/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://zephira.ai/blog/
created: '2026-11-29'
description: Zephira provides real-time access to verified company records, ownership structures, and financial filings for over 300 million businesses worldwide. Sourced directly from government registries in more than 150 countries, the platform turns official registry data into structured, searchable company information, enabling developers to integrate comprehensive corporate data into their applications.
image: https://zephira.ai/wp-content/uploads/2025/04/9866.png
json_schemas:
- name: DateRange
  property_count: 2
  slug: zephira-ai-date-range
- name: FiledFinancialsResponse
  property_count: 0
  slug: zephira-ai-filed-financials-response
- name: PercentageRange
  property_count: 2
  slug: zephira-ai-percentage-range
jsonld:
- class_count: 8
  name: Zephira Ai Context
  property_count: 26
  slug: zephira-ai-context
layout: provider
modified: '2026-11-29'
name: Zephira
nav: Providers
network: true
overview: 'Zephira publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Company identity API, Complete profile API, Financials API, and 1 more. Tagged areas include Company, Data, Finance, and Real-Time.


  The Zephira catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zephira''s developer surface includes signup flow, getting-started guide, authentication, documentation, API reference, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Zephira Plans Pricing
  plan_count: 5
  slug: zephira-ai-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Zephira API Rules
  rule_count: 74
  severity_counts:
    error: 69
    hint: 0
    info: 3
    warn: 2
  slug: zephira-ai-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 50.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.7
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.0
    developer_ergonomics: 52.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Zephira Authentication
  slug: zephira-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Zephira Domain Security
  slug: zephira-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: zephira-ai-people-ownership-report
  slug: zephira-ai-people-ownership-report
  url: https://artifacts.apis.io/zephira-ai/skills/zephira-ai-people-ownership-report.md
slug: zephira-ai
tags:
- Company
- Data
- Finance
- Real-Time
website: https://zephira.ai/
---
