---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Production List Agentic Access
  operation_count: 7
  slug: productionlist-com-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://api.productionlist.com
  baseurl_source: declared
  description: The Companies API from Production List — 2 operation(s) for companies.
  name: Production List Companies API
  slug: productionlist-com-companies-api
- baseURL: https://api.productionlist.com
  baseurl_source: declared
  description: The Productions API from Production List — 3 operation(s) for productions.
  name: Production List Productions API
  slug: productionlist-com-productions-api
- baseURL: https://api.productionlist.com
  baseurl_source: declared
  description: The Taxonomies API from Production List — 1 operation(s) for taxonomies.
  name: Production List Taxonomies API
  slug: productionlist-com-taxonomies-api
- baseURL: https://api.productionlist.com
  baseurl_source: declared
  description: The Weekly Edition API from Production List — 1 operation(s) for weekly edition.
  name: Production List Weekly Edition API
  slug: productionlist-com-weekly-edition-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/productionlist-com/capabilities/productionlist-com-capability-edges.yml
  title: Production List Business Capability Map
  type: CapabilityMap
  url: capabilities/productionlist-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/productionlist-com/agentic-access/productionlist-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/productionlist-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/productionlist-com/rules/productionlist-com-rules.yml
  title: ''
  type: Spectral
  url: rules/productionlist-com-rules.yml
- group: design
  href: https://artifacts.apis.io/productionlist-com/json-ld/productionlist-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/productionlist-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/productionlist-com/vocabulary/productionlist-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/productionlist-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/productionlist-com/data-model/productionlist-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/productionlist-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/productionlist-com/errors/productionlist-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/productionlist-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/productionlist-com/conformance/productionlist-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/productionlist-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/productionlist-com/llms/productionlist-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/productionlist-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/productionlist-com/well-known/productionlist-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/productionlist-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/productionlist-com/hosts/productionlist-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/productionlist-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/productionlist-com/vendors/productionlist-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/productionlist-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.productionlist.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.productionlist.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.productionlist.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.productionlist.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://api.productionlist.com/docs
- group: auth
  href: https://artifacts.apis.io/productionlist-com/authentication/productionlist-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/productionlist-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/productionlist-com/security/productionlist-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/productionlist-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://productionlist.com/
created: '2026-11-21'
description: Production List is a directory of film and TV productions, published by the Film & Television Industry Alliance. It provides a searchable database of productions in development, pre‑production and production, offering members access to production office contacts and industry insights. The platform aims to connect creators, studios, and professionals across the entertainment sector, facilitating collaboration and discovery of new projects.
image: https://www.productionlist.com/opengraph-image-12o0cb?a04d7c24a4ee9de3
json_schemas:
- name: ChangeEvent
  property_count: 3
  slug: productionlist-com-change-event
- name: Company
  property_count: 11
  slug: productionlist-com-company
- name: ListMeta
  property_count: 5
  slug: productionlist-com-list-meta
- name: Production
  property_count: 16
  slug: productionlist-com-production
jsonld:
- class_count: 5
  name: Productionlist Com Context
  property_count: 32
  slug: productionlist-com-context
layout: provider
modified: '2026-11-21'
name: Production List
nav: Providers
network: true
overview: 'Production List publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Companies API, Productions API, Taxonomies API, and 1 more. Tagged areas include Film, Television, Production, Directory, and Entertainment.


  The Production List catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Production List''s developer surface includes engineering blog, API reference, authentication, and 17 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Production List API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: productionlist-com-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 36.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.51
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 68.5
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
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
  name: Production List Authentication
  slug: productionlist-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Production List Domain Security
  slug: productionlist-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: productionlist-com
tags:
- Film
- Television
- Production
- Directory
- Entertainment
website: https://productionlist.com/
---
