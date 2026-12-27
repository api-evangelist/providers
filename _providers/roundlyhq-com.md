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
- description: Free, keyless, read‑only JSON API serving official U.S. registered nurse labor market data from BLS OEWS.
  name: US RN Labor Market API
  slug: us-rn-labor-market-api
- baseURL: https://roundlyhq.com/data/api
  baseurl_source: declared
  description: 'Free, keyless, read-only JSON API serving official U.S. registered nurse (RN, SOC 29-1141) labor market data: BLS OEWS May 2025 wages and employment for the U.S., 50 states, DC, 3 territories and 525 '
  name: US RN Labor Market API API
  slug: us-rn-labor-market-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/roundlyhq-com/rules/roundlyhq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/roundlyhq-com-rules.yml
- group: design
  href: https://artifacts.apis.io/roundlyhq-com/json-ld/roundlyhq-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/roundlyhq-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/roundlyhq-com/vocabulary/roundlyhq-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roundlyhq-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/roundlyhq-com/data-model/roundlyhq-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/roundlyhq-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/roundlyhq-com/errors/roundlyhq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/roundlyhq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/roundlyhq-com/conformance/roundlyhq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roundlyhq-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/roundlyhq-com/hosts/roundlyhq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roundlyhq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/roundlyhq-com/vendors/roundlyhq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roundlyhq-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://roundlyhq.com/press/
- group: auth
  href: https://artifacts.apis.io/roundlyhq-com/security/roundlyhq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roundlyhq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roundlyhq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://roundlyhq.com/data/api/
- group: docs
  title: ''
  type: APIReference
  url: https://roundlyhq.com/data/api/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://roundlyhq.com/start/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roundlyhq.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roundlyhq.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://roundlyhq.com/blog
created: '2026-12-02'
description: Roundly provides a free US registered‑nurse labor market API that aggregates data from the Bureau of Labor Statistics Occupational Employment Statistics (OEWS). The service offers detailed employment, wage, and industry insights for registered nurses across the United States, enabling developers to build applications for career planning, workforce analytics, and healthcare staffing solutions.
json_schemas:
- name: Compare
  property_count: 3
  slug: roundlyhq-com-compare
- name: Industry
  property_count: 10
  slug: roundlyhq-com-industry
- name: Metro
  property_count: 11
  slug: roundlyhq-com-metro
- name: Projection
  property_count: 14
  slug: roundlyhq-com-projection
- name: State
  property_count: 13
  slug: roundlyhq-com-state
- name: WagePosition
  property_count: 9
  slug: roundlyhq-com-wage-position
jsonld:
- class_count: 14
  name: Roundlyhq Com Context
  property_count: 76
  slug: roundlyhq-com-context
layout: provider
modified: '2026-12-02'
name: US RN Labor Market (Roundly)
nav: Providers
network: true
overview: 'US RN Labor Market (Roundly) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including US RN Labor Market API API, and 1 more. Tagged areas include Company, Nursing, Healthcare, and Labor Market.


  The US RN Labor Market (Roundly) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  US RN Labor Market (Roundly)''s developer surface includes documentation, API reference, getting-started guide, engineering blog, and 13 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: US RN Labor Market (Roundly) API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: roundlyhq-com-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 34.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.1
  coverage:
    artifact_dirs: 17
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 60.3
    developer_ergonomics: 30.2
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: US RN Labor Market (Roundly) Domain Security
  slug: roundlyhq-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: roundlyhq-com
tags:
- Company
- Nursing
- Healthcare
- Labor Market
website: https://roundlyhq.com/
---
