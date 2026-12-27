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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SimSift Agentic Access
  operation_count: 6
  slug: simsift-co-uk-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://simsift.co.uk/api/v1
  baseurl_source: declared
  description: Freshness status and the optional MCP server.
  name: SimSift Meta API
  slug: simsift-co-uk-meta-api
- baseURL: https://simsift.co.uk/api/v1
  baseurl_source: declared
  description: Verified UK prices, each with a SimSift link.
  name: SimSift Prices API
  slug: simsift-co-uk-prices-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/simsift-co-uk/agentic-access/simsift-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simsift-co-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/simsift-co-uk/rules/simsift-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/simsift-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/simsift-co-uk/json-ld/simsift-co-uk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/simsift-co-uk-context.jsonld
- group: design
  href: https://artifacts.apis.io/simsift-co-uk/vocabulary/simsift-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simsift-co-uk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/simsift-co-uk/data-model/simsift-co-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/simsift-co-uk-data-model.yml
- group: auth
  href: https://artifacts.apis.io/simsift-co-uk/security/simsift-co-uk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/simsift-co-uk-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/simsift-co-uk/errors/simsift-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simsift-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simsift-co-uk/conformance/simsift-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simsift-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/simsift-co-uk/llms/simsift-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simsift-co-uk-llms.txt
- group: auth
  href: https://artifacts.apis.io/simsift-co-uk/well-known/simsift-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simsift-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/simsift-co-uk/well-known/simsift-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simsift-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/simsift-co-uk/hosts/simsift-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simsift-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/simsift-co-uk/vendors/simsift-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simsift-co-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/simsift-co-uk/security/simsift-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/simsift-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/simsift-co-uk/security/simsift-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simsift-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simsift.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://simsift.co.uk/api/v1/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simsift.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simsift.co.uk/privacy
created: '2026-11-29'
description: SimSift provides a free, read‑only API that aggregates UK SIM‑only mobile plans, phone deals and refurbished tech pricing. The service verifies each deal within 36 hours, returns true monthly cost, and includes links to the original SimSift pages. It enforces fair‑use limits of 60 requests per minute and caches results for up to five minutes, allowing developers to quote accurate pricing without storing data.
image: https://simsift.co.uk/og/cards/sift.jpg
json_schemas:
- name: ListEnvelope
  property_count: 9
  slug: simsift-co-uk-list-envelope
- name: Phone
  property_count: 17
  slug: simsift-co-uk-phone
- name: Refurbished
  property_count: 16
  slug: simsift-co-uk-refurbished
- name: SimOnly
  property_count: 20
  slug: simsift-co-uk-sim-only
jsonld:
- class_count: 3
  name: Simsift Co Uk Context
  property_count: 15
  slug: simsift-co-uk-context
layout: provider
modified: '2026-11-29'
name: SimSift
nav: Providers
network: true
overview: 'SimSift publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Meta API and Prices API. Tagged areas include Company, Pricing, SIM, and United Kingdom.


  The SimSift catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SimSift''s developer surface includes documentation and 18 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: SimSift API Rules
  rule_count: 51
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 2
  slug: simsift-co-uk-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.2
      facet: regulatory
      mean: 20.4
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.25
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.5
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 9.5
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
  previous_composite: 33.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SimSift Domain Security
  slug: simsift-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SimSift Vulnerability Disclosure
  slug: simsift-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: simsift-co-uk
tags:
- Company
- Pricing
- SIM
- United Kingdom
website: https://simsift.co.uk/
---
