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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Marginalia Search Agentic Access
  operation_count: 5
  slug: marginalia-search-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api2.marginalia-search.com
  baseurl_source: declared
  description: Manage named search filters (new API only).
  name: Marginalia Search Filters API
  slug: marginalia-search-filters-api
- baseURL: https://api2.marginalia-search.com
  baseurl_source: declared
  description: Search the Marginalia index.
  name: Marginalia Search API
  slug: marginalia-search-search-api
artifact_total: 15
collections:
- collection_type: open
  name: Marginalia Search Filters API
  slug: open-marginalia-search-filters-api
- collection_type: open
  name: Marginalia Filters Search API
  slug: open-marginalia-search-search-api
- collection_type: open
  name: Marginalia Search API
  slug: open-marginalia-search
common:
- group: agent
  href: https://artifacts.apis.io/marginalia-search/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/marginalia-search/rules/marginalia-search-rules.yml
  title: ''
  type: Spectral
  url: rules/marginalia-search-rules.yml
- group: design
  href: https://artifacts.apis.io/marginalia-search/json-ld/marginalia-search-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marginalia-search-context.jsonld
- group: design
  href: https://artifacts.apis.io/marginalia-search/vocabulary/marginalia-search-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marginalia-search-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/marginalia-search/data-model/marginalia-search-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marginalia-search-data-model.yml
- group: design
  href: https://artifacts.apis.io/marginalia-search/errors/marginalia-search-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/marginalia-search-problem-types.yml
- group: design
  href: https://artifacts.apis.io/marginalia-search/conformance/marginalia-search-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marginalia-search-conformance.yml
- group: other
  href: https://artifacts.apis.io/marginalia-search/hosts/marginalia-search-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marginalia-search-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://about.marginalia-search.com/article/privacy/
- group: commercial
  href: https://artifacts.apis.io/marginalia-search/plans/marginalia-search-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marginalia-search-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/marginalia-search/rate-limits/marginalia-search-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marginalia-search-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/marginalia-search/finops/marginalia-search-finops.yml
  title: ''
  type: FinOps
  url: finops/marginalia-search-finops.yml
- group: agent
  href: https://artifacts.apis.io/marginalia-search/agentic-access/marginalia-search-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marginalia-search-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/marginalia-search/security/marginalia-search-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marginalia-search-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/marginalia-search/authentication/marginalia-search-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marginalia-search-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://marginalia-search.com/
- group: docs
  title: ''
  type: Documentation
  url: https://about.marginalia-search.com/article/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://polar.sh/marginalia-search/portal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MarginaliaSearch
- group: operate
  title: ''
  type: Contact
  url: mailto:contact@marginalia-search.com
coverage:
  checked: '2026-12-10'
  detail: OpenAPI spec at https://api.polar.sh/openapi.json returned 405 Method Not Allowed, and ownership could not be verified.
  evidence:
  - status: 405
    url: https://api.polar.sh/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-02-06'
description: Marginalia Search is a small independent do-it-yourself search engine that indexes surprising, content‑rich websites without intrusive ads, cookies, or newsletters. It provides a public API at api2.marginalia-search.com allowing developers to perform web searches, retrieve results with customizable parameters, and integrate a privacy‑focused search experience into applications. The service offers free non‑commercial keys, paid commercial plans, and detailed documentation for developers.
finops:
- has_sources: false
  method: generated
  name: Marginalia Search Finops
  primary_unit: request
  service_category: API
  slug: marginalia-search-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marginalia-search.png
json_schemas:
- name: SearchResponse
  property_count: 3
  slug: marginalia-search-search-response
jsonld:
- class_count: 2
  name: Marginalia Search Context
  property_count: 6
  slug: marginalia-search-context
layout: provider
modified: '2026-09-16'
name: Marginalia Search
nav: Providers
network: true
overview: 'Marginalia Search publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Filters API, and 1 more. Tagged areas include Open Source, Search, Web Search, and Privacy.


  The Marginalia Search catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Marginalia Search''s developer surface includes authentication, documentation, pricing, and 17 more developer resources.'
plans:
- name: Marginalia Search Plans Pricing
  plan_count: 3
  slug: marginalia-search-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Marginalia Search Rate Limits
  slug: marginalia-search-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Marginalia Search API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: marginalia-search-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.65
  coverage:
    artifact_dirs: 28
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 63.7
    developer_ergonomics: 22.7
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 34.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/marginalia-search/marginalia-search-2026-06-20T184938.png
security:
- kind: authentication
  name: Marginalia Search Authentication
  slug: marginalia-search-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Marginalia Search Domain Security
  slug: marginalia-search-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: marginalia-search-manage-filters
  slug: marginalia-search-manage-filters
  url: https://artifacts.apis.io/marginalia-search/skills/marginalia-search-manage-filters.md
slug: marginalia-search
tags:
- Open Source
- Search
- Web Search
- Privacy
website: https://marginalia-search.com/
---
