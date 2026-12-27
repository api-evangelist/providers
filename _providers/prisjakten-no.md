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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Prisjakten Agentic Access
  operation_count: 6
  slug: prisjakten-no-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://prisjakten.no
  baseurl_source: declared
  description: The Grocery API from Prisjakten — 3 operation(s) for grocery.
  name: Prisjakten Grocery API
  slug: prisjakten-no-grocery-api
- baseURL: https://prisjakten.no
  baseurl_source: declared
  description: The Products API from Prisjakten — 1 operation(s) for products.
  name: Prisjakten Products API
  slug: prisjakten-no-products-api
- baseURL: https://prisjakten.no
  baseurl_source: declared
  description: The Search API from Prisjakten — 1 operation(s) for search.
  name: Prisjakten Search API
  slug: prisjakten-no-search-api
- baseURL: https://prisjakten.no
  baseurl_source: declared
  description: The Status API from Prisjakten — 1 operation(s) for status.
  name: Prisjakten Status API
  slug: prisjakten-no-status-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/prisjakten-no/agentic-access/prisjakten-no-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prisjakten-no-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/prisjakten-no/rules/prisjakten-no-rules.yml
  title: ''
  type: Spectral
  url: rules/prisjakten-no-rules.yml
- group: design
  href: https://artifacts.apis.io/prisjakten-no/json-ld/prisjakten-no-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prisjakten-no-context.jsonld
- group: design
  href: https://artifacts.apis.io/prisjakten-no/vocabulary/prisjakten-no-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prisjakten-no-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/prisjakten-no/data-model/prisjakten-no-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prisjakten-no-data-model.yml
- group: design
  href: https://artifacts.apis.io/prisjakten-no/errors/prisjakten-no-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prisjakten-no-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prisjakten-no/conformance/prisjakten-no-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prisjakten-no-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prisjakten-no/llms/prisjakten-no-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prisjakten-no-llms.txt
- group: other
  href: https://artifacts.apis.io/prisjakten-no/a2a/prisjakten-no-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/prisjakten-no-a2a.yml
- group: agent
  href: https://artifacts.apis.io/prisjakten-no/well-known/prisjakten-no-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prisjakten-no-well-known.yml
- group: other
  href: https://artifacts.apis.io/prisjakten-no/hosts/prisjakten-no-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prisjakten-no-hosts.yml
- group: other
  href: https://artifacts.apis.io/prisjakten-no/vendors/prisjakten-no-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prisjakten-no-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://prisjakten.no/auth/login
- group: auth
  href: https://artifacts.apis.io/prisjakten-no/security/prisjakten-no-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prisjakten-no-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prisjakten.no/
- group: docs
  title: ''
  type: Documentation
  url: https://prisjakten.no/guide
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prisjakten.no/personvern
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prisjakten.no/vilkar
created: '2026-11-21'
description: Prisjakten.no er en uavhengig norsk prissammenligningstjeneste som følger prisene hos 180+ norske nettbutikker, med full prishistorikk og gratis prisvarsler. Tjenesten dekker elektronikk, hjem, sport, helse, bøker og dagligvarer, og gir brukerne mulighet til å se hvor produktet er billigst akkurat nå, samt motta prisvarsler via e‑post og push.
image: https://prisjakten.no/opengraph-image?39f88070f4ab590f
json_schemas:
- name: Produkt
  property_count: 5
  slug: prisjakten-no-produkt
- name: Soketreff
  property_count: 6
  slug: prisjakten-no-soketreff
- name: Status
  property_count: 4
  slug: prisjakten-no-status
jsonld:
- class_count: 4
  name: Prisjakten No Context
  property_count: 12
  slug: prisjakten-no-context
layout: provider
modified: '2026-11-21'
name: Prisjakten
nav: Providers
network: true
overview: 'Prisjakten publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Grocery API, Products API, Search API, and 1 more. Tagged areas include Company, Price Comparison, Norwegian, E-Commerce, and Consumer.


  The Prisjakten catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Prisjakten''s developer surface includes documentation and 17 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Prisjakten API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 1
  slug: prisjakten-no-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 35.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.1
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 43.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 61.5
    developer_ergonomics: 9.3
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Prisjakten Domain Security
  slug: prisjakten-no-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: prisjakten-no
tags:
- Company
- Price Comparison
- Norwegian
- E-Commerce
- Consumer
website: https://prisjakten.no/
---
