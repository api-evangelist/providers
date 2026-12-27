---
access_model:
  confidence: high
  label: Free, no key
  onboarding: unknown
  pricing: free
  public: true
  source:
  - https://irvineautosales.github.io/california-vehicle-sales-tax-rates/openapi.json
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Irvine Used Cars Agentic Access
  operation_count: 1
  slug: irvineautosales-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://www.irvineautosales.com
  baseurl_source: declared
  description: Single GET of a static JSON rate table giving the combined California sales and use tax rate for every city, town and unincorporated county area, from CDTFA rates effective 2026-10-01. No authenticati
  name: California Vehicle Sales Tax Rates API
  slug: california-vehicle-sales-tax-rates-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/irvineautosales-com/conventions/irvineautosales-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/irvineautosales-com-conventions.yml
- group: agent
  href: https://artifacts.apis.io/irvineautosales-com/agentic-access/irvineautosales-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/irvineautosales-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/irvineautosales-com/rules/irvineautosales-com-rules.yml
  title: ''
  type: Spectral
  url: rules/irvineautosales-com-rules.yml
- group: design
  href: https://artifacts.apis.io/irvineautosales-com/json-ld/irvineautosales-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/irvineautosales-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/irvineautosales-com/vocabulary/irvineautosales-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/irvineautosales-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/irvineautosales-com/data-model/irvineautosales-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/irvineautosales-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/irvineautosales-com/conformance/irvineautosales-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/irvineautosales-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/irvineautosales-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/irvineautosales-com/llms/irvineautosales-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/irvineautosales-com-llms.txt
- group: other
  href: https://artifacts.apis.io/irvineautosales-com/hosts/irvineautosales-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/irvineautosales-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/irvineautosales-com/vendors/irvineautosales-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/irvineautosales-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.irvineautosales.com/terms/
- group: start
  title: ''
  type: SignUp
  url: https://www.irvineautosales.com/blog/registering-out-of-state-car-in-california/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.irvineautosales.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.irvineautosales.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/irvineautosales
- group: auth
  href: https://artifacts.apis.io/irvineautosales-com/security/irvineautosales-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/irvineautosales-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.irvineautosales.com/tools/california-car-sales-tax-calculator/
- group: docs
  title: ''
  type: Documentation
  url: https://www.irvineautosales.com/tools/california-vehicle-sales-tax-rates/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/irvineautosales/california-vehicle-sales-tax-rates
created: '2026-12-02'
description: Irvine Used Cars (irvineautosales.com) is an Irvine, California used-car dealer that publishes a free, read-only static JSON API of California vehicle sales and use tax rates by city, town and unincorporated county area, compiled from CDTFA rates effective October 1, 2026. The API is described by a published OpenAPI 3.0 contract, needs no key, and the compilation is licensed CC BY 4.0. It backs the dealer's web-based car sales tax calculator.
json_schemas:
- name: RateTable
  property_count: 2
  slug: irvineautosales-com-rate-table
jsonld:
- class_count: 2
  name: Irvineautosales Com Context
  property_count: 8
  slug: irvineautosales-com-context
layout: provider
modified: '2026-12-06'
name: Irvine Used Cars
nav: Providers
network: true
overview: 'Irvine Used Cars publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: California Vehicle Sales Tax Rates API. Tagged areas include Company, Tax, California, and Vehicles.


  The Irvine Used Cars catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Irvine Used Cars'' developer surface includes signup flow, engineering blog, documentation, and 17 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 0
  name: Irvine Used Cars Rate Limits
  slug: irvineautosales-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Irvine Used Cars API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: irvineautosales-com-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 31.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.0
  coverage:
    artifact_dirs: 24
    catalog_earned: 46.2
    catalog_earned_first_party: 0.0
    catalog_gap: 68.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 55.0
    developer_ergonomics: 13.4
    discoverability: 60.7
    operational_transparency: 4.8
  previous_composite: 31.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/irvineautosales-com/irvineautosales-com-2026-12-08T221323.png
security:
- kind: domain-security
  name: Irvine Used Cars Domain Security
  slug: irvineautosales-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: look-up-california-vehicle-tax-rate
  slug: irvineautosales-com-look-up-california-vehicle-tax-rate
  url: https://artifacts.apis.io/irvineautosales-com/skills/irvineautosales-com-look-up-california-vehicle-tax-rate.md
slug: irvineautosales-com
tags:
- Company
- Tax
- California
- Vehicles
website: https://www.irvineautosales.com/tools/california-car-sales-tax-calculator/
---
