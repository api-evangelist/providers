---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Mandaê services including tracking, freight calculation, and order creation.
  name: Mandaê API
  slug: manda
- baseURL: https://api.mandae.com.br
  baseurl_source: declared
  description: 'API Mandaê Data API: 3 operations.'
  name: API Mandaê Data API
  slug: api-manda-data-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/mandae-technologies/rules/mandae-technologies-rules.yml
  title: ''
  type: Spectral
  url: rules/mandae-technologies-rules.yml
- group: design
  href: https://artifacts.apis.io/mandae-technologies/json-ld/mandae-technologies-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mandae-technologies-context.jsonld
- group: design
  href: https://artifacts.apis.io/mandae-technologies/vocabulary/mandae-technologies-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mandae-technologies-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mandae-technologies/conformance/mandae-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mandae-technologies-conformance.yml
- group: design
  href: https://artifacts.apis.io/mandae-technologies/data-model/mandae-technologies-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mandae-technologies-data-model.yml
- group: start
  href: https://artifacts.apis.io/mandae-technologies/sandbox/mandae-technologies-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mandae-technologies-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/mandae-technologies/well-known/mandae-technologies-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mandae-technologies-security.txt
- group: agent
  href: https://artifacts.apis.io/mandae-technologies/well-known/mandae-technologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mandae-technologies-well-known.yml
- group: other
  href: https://artifacts.apis.io/mandae-technologies/hosts/mandae-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mandae-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/mandae-technologies/vendors/mandae-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mandae-technologies-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mandae.com.br/politica-de-privacidade/
- group: company
  title: ''
  type: Blog
  url: https://www.mandae.com.br/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.mandae.com.br/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/mandae-technologies/security/mandae-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mandae-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mandae.com.br/
created: '2026-12-15'
description: Mandae is a private company that was listed on secondary-market platforms. It completed a merger and acquisition with Nuvemshop on October 1, 2021. Forge, a marketplace, provides historical stock and financing details for Mandae, but the company no longer actively tracks it. The available information indicates Mandae operated in the private company sector, offering equity and investment opportunities before its acquisition.
json_schemas:
- name: AdicionarEncomenda
  property_count: 4
  slug: mandae-technologies-adicionar-encomenda
- name: CalculoFrete
  property_count: 2
  slug: mandae-technologies-calculo-frete
- name: ConsultarTracking
  property_count: 6
  slug: mandae-technologies-consultar-tracking
jsonld:
- class_count: 3
  name: Mandae Technologies Context
  property_count: 12
  slug: mandae-technologies-context
layout: provider
modified: '2026-12-15'
name: Mandae
nav: Providers
network: true
overview: 'Mandae publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API Mandaê Data API, and 1 more. Tagged areas include Company, Private, Investment, M&A, and Marketplace.


  The Mandae catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mandae''s developer surface includes sandbox, engineering blog, API reference, and 13 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Mandae API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: mandae-technologies-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.3
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 45.9
    developer_ergonomics: 16.3
    discoverability: 80.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Mandae Domain Security
  slug: mandae-technologies-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mandae-technologies
tags:
- Company
- Private
- Investment
- M&A
- Marketplace
website: https://www.mandae.com.br/
---
