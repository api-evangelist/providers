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
    agent_skills: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Indexed Agentic Access
  operation_count: 19
  slug: indexed-vc-agentic-access
  summary_line: 19 operations · 8 acting
api_count: 1
apis:
- baseURL: https://indexed.vc/api/v1
  baseurl_source: declared
  description: The Companies API from Indexed — 3 operation(s) for companies.
  name: Indexed Companies API
  slug: indexed-vc-companies-api
- baseURL: https://indexed.vc/api/v1
  baseurl_source: declared
  description: The Enrich API from Indexed — 1 operation(s) for enrich.
  name: Indexed Enrich API
  slug: indexed-vc-enrich-api
- baseURL: https://indexed.vc/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Industries API from Indexed — 1 operation(s) for industries.
  name: Indexed Industries API
  slug: indexed-vc-industries-api
- baseURL: https://indexed.vc/api/v1
  baseurl_source: declared
  description: The Investors API from Indexed — 2 operation(s) for investors.
  name: Indexed Investors API
  slug: indexed-vc-investors-api
- baseURL: https://indexed.vc/api/v1
  baseurl_source: declared
  description: The Reveal API from Indexed — 1 operation(s) for reveal.
  name: Indexed Reveal API
  slug: indexed-vc-reveal-api
- baseURL: https://indexed.vc/api/v1
  baseurl_source: declared
  description: The Scheduled Exports API from Indexed — 2 operation(s) for scheduled exports.
  name: Indexed Scheduled Exports API
  slug: indexed-vc-scheduled-exports-api
- baseURL: https://indexed.vc/api/v1
  baseurl_source: declared
  description: The Usage API from Indexed — 1 operation(s) for usage.
  name: Indexed Usage API
  slug: indexed-vc-usage-api
- baseURL: https://indexed.vc/api/v1
  baseurl_source: declared
  description: The Webhooks API from Indexed — 4 operation(s) for webhooks.
  name: Indexed Webhooks API
  slug: indexed-vc-webhooks-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/indexed-vc/capabilities/indexed-vc-capability-edges.yml
  title: Indexed Business Capability Map
  type: CapabilityMap
  url: capabilities/indexed-vc-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/indexed-vc/agentic-access/indexed-vc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/indexed-vc-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/indexed-vc/plans/indexed-vc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/indexed-vc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/indexed-vc/rules/indexed-vc-rules.yml
  title: ''
  type: Spectral
  url: rules/indexed-vc-rules.yml
- group: design
  href: https://artifacts.apis.io/indexed-vc/json-ld/indexed-vc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/indexed-vc-context.jsonld
- group: design
  href: https://artifacts.apis.io/indexed-vc/vocabulary/indexed-vc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/indexed-vc-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/indexed-vc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/indexed-vc/data-model/indexed-vc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/indexed-vc-data-model.yml
- group: design
  href: https://artifacts.apis.io/indexed-vc/errors/indexed-vc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/indexed-vc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/indexed-vc/conformance/indexed-vc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/indexed-vc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/indexed-vc/llms/indexed-vc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/indexed-vc-llms.txt
- group: other
  href: https://artifacts.apis.io/indexed-vc/hosts/indexed-vc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/indexed-vc-hosts.yml
- group: other
  href: https://artifacts.apis.io/indexed-vc/vendors/indexed-vc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/indexed-vc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/indexed-vc/authentication/indexed-vc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/indexed-vc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/indexed-vc/security/indexed-vc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indexed-vc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://indexed.vc
- group: docs
  title: ''
  type: Documentation
  url: https://indexed.vc/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://indexed.vc/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://indexed.vc/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://indexed.vc/privacy
- group: operate
  title: ''
  type: Support
  url: https://indexed.vc/contact
- group: commercial
  href: https://artifacts.apis.io/indexed-vc/terms/indexed-vc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/indexed-vc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/indexed-vc/privacy/indexed-vc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/indexed-vc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/indexed-vc/eligibility/indexed-vc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/indexed-vc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/indexed-vc/ai-preferences/indexed-vc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/indexed-vc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/indexed-vc/data-license/indexed-vc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/indexed-vc-data-license.yml
created: '2026-10-02'
description: Indexed provides a private-company intelligence platform offering searchable data on companies, investors, and funding rounds. Users can look up companies by name or domain, explore detailed funding histories, investor relationships, and export data via a REST API. The service includes tiered pricing with free credits and paid plans for higher usage, API keys for authentication, and features such as bulk enrichment, webhooks, and scheduled exports.
finops:
- has_sources: true
  method: derived
  name: Indexed Finops
  primary_unit: seat
  service_category: ''
  slug: indexed-vc-finops
  template: false
image: https://indexed.vc/opengraph-image?2ed8c04617ed383e
json_schemas:
- name: CompanyCard
  property_count: 14
  slug: indexed-vc-company-card
- name: CompanyDomainLookupItem
  property_count: 0
  slug: indexed-vc-company-domain-lookup-item
- name: CompanyProfile
  property_count: 23
  slug: indexed-vc-company-profile
- name: IndustryFilter
  property_count: 3
  slug: indexed-vc-industry-filter
- name: InvestorProfile
  property_count: 19
  slug: indexed-vc-investor-profile
- name: SearchPageMeta
  property_count: 13
  slug: indexed-vc-search-page-meta
- name: UsageData
  property_count: 12
  slug: indexed-vc-usage-data
jsonld:
- class_count: 14
  name: Indexed Vc Context
  property_count: 93
  slug: indexed-vc-context
layout: provider
modified: '2026-10-02'
name: Indexed
nav: Providers
network: true
overview: 'Indexed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Companies API, Enrich API, Industries API, and 5 more. Tagged areas include Company, Data, Private Company, and Funding.


  The Indexed catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Indexed''s developer surface includes authentication, documentation, pricing, support, and 22 more developer resources.'
plans:
- name: Indexed Plans Pricing
  plan_count: 5
  slug: indexed-vc-plans-pricing
- name: Indexed Price Estimates
  plan_count: 0
  slug: indexed-vc-price-estimates
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Indexed API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 3
    warn: 1
  slug: indexed-vc-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.03
  coverage:
    artifact_dirs: 31
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 83.5
    developer_ergonomics: 27.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/indexed-vc/indexed-vc-2026-10-11T105655.png
security:
- kind: authentication
  name: Indexed Authentication
  slug: indexed-vc-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Indexed Domain Security
  slug: indexed-vc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: indexed-vc-search-and-retrieve-company
  slug: indexed-vc-search-and-retrieve-company
  url: https://artifacts.apis.io/indexed-vc/skills/indexed-vc-search-and-retrieve-company.md
slug: indexed-vc
tags:
- Company
- Data
- Private Company
- Funding
website: https://indexed.vc
---
