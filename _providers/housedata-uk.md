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
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: HouseData.uk Agentic Access
  operation_count: 3
  slug: housedata-uk-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://housedata.uk/api/v1/prism
  baseurl_source: declared
  description: Consent-gap risk scores for individual properties.
  name: HouseData.uk Scoring API
  slug: housedata-uk-scoring-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/housedata-uk/capabilities/housedata-uk-capability-edges.yml
  title: HouseData.uk Business Capability Map
  type: CapabilityMap
  url: capabilities/housedata-uk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/housedata-uk/agentic-access/housedata-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/housedata-uk-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/housedata-uk/plans/housedata-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/housedata-uk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/housedata-uk/rules/housedata-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/housedata-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/housedata-uk/json-ld/housedata-uk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/housedata-uk-context.jsonld
- group: design
  href: https://artifacts.apis.io/housedata-uk/vocabulary/housedata-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/housedata-uk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/housedata-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/housedata-uk/data-model/housedata-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/housedata-uk-data-model.yml
- group: design
  href: https://artifacts.apis.io/housedata-uk/errors/housedata-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/housedata-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/housedata-uk/conformance/housedata-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/housedata-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/housedata-uk/llms/housedata-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/housedata-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/housedata-uk/hosts/housedata-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/housedata-uk-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://housedata.uk/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://housedata.uk/for/developers
- group: auth
  href: https://artifacts.apis.io/housedata-uk/authentication/housedata-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/housedata-uk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/housedata-uk/security/housedata-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/housedata-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://housedata.uk/
- group: docs
  title: ''
  type: APIReference
  url: https://housedata.uk/prism
- group: start
  title: ''
  type: GettingStarted
  url: https://housedata.uk/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://housedata.uk/contact
- group: company
  title: ''
  type: Blog
  url: https://housedata.uk/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://housedata.uk/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://housedata.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://housedata.uk/privacy
- group: auth
  href: https://artifacts.apis.io/housedata-uk/security/housedata-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/housedata-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://housedata.uk/
created: '2026-11-11'
description: HouseData.uk provides free UK property data, aggregating official EPC, flood risk, planning applications, and price history for any postcode. It also offers landlord compliance tools for the 2030 MEES regulations, with paid full reports and investor reports. The service is web‑based, no sign‑up required for basic searches, and includes APIs for property data access.
image: https://housedata.uk/og-image.png
json_schemas:
- name: BatchItemError
  property_count: 3
  slug: housedata-uk-batch-item-error
- name: ScoreRequest
  property_count: 7
  slug: housedata-uk-score-request
- name: ScoreResult
  property_count: 25
  slug: housedata-uk-score-result
jsonld:
- class_count: 7
  name: Housedata Uk Context
  property_count: 40
  slug: housedata-uk-context
layout: provider
modified: '2026-11-11'
name: HouseData.uk
nav: Providers
network: true
overview: 'HouseData.uk publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Scoring API. Tagged areas include Company, Property, Data, United Kingdom, and Free.


  The HouseData.uk catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HouseData.uk''s developer surface includes documentation, authentication, API reference, getting-started guide, support, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: HouseData.uk Plans Pricing
  plan_count: 6
  slug: housedata-uk-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: HouseData.uk API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: housedata-uk-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.97
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 62.1
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/housedata-uk/housedata-uk-2026-12-08T215140.png
security:
- kind: authentication
  name: HouseData.uk Authentication
  slug: housedata-uk-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: HouseData.uk Domain Security
  slug: housedata-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: housedata-uk
tags:
- Company
- Property
- Data
- United Kingdom
- Free
website: https://housedata.uk/
---
