---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: myself.md Agentic Access
  operation_count: 4
  slug: myself-md-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://myself.md
  baseurl_source: declared
  description: The Blog API from myself.md — 2 operation(s) for blog.
  name: myself.md Blog API
  slug: myself-md-blog-api
- baseURL: https://myself.md
  baseurl_source: declared
  description: The Dataset Catalog API from myself.md — 1 operation(s) for dataset catalog.
  name: myself.md Dataset Catalog API
  slug: myself-md-dataset-catalog-api
- baseURL: https://myself.md
  baseurl_source: declared
  description: The Queries API from myself.md — 1 operation(s) for queries.
  name: myself.md Queries API
  slug: myself-md-queries-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/myself-md/agentic-access/myself-md-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/myself-md-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/myself-md/plans/myself-md-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/myself-md-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/myself-md/rules/myself-md-rules.yml
  title: ''
  type: Spectral
  url: rules/myself-md-rules.yml
- group: design
  href: https://artifacts.apis.io/myself-md/json-ld/myself-md-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/myself-md-context.jsonld
- group: design
  href: https://artifacts.apis.io/myself-md/vocabulary/myself-md-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/myself-md-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/myself-md/data-model/myself-md-data-model.yml
  title: ''
  type: DataModel
  url: data-model/myself-md-data-model.yml
- group: auth
  href: https://artifacts.apis.io/myself-md/authentication/myself-md-authentication.yml
  title: ''
  type: Authentication
  url: authentication/myself-md-authentication.yml
- group: design
  href: https://artifacts.apis.io/myself-md/errors/myself-md-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/myself-md-problem-types.yml
- group: design
  href: https://artifacts.apis.io/myself-md/conformance/myself-md-conformance.yml
  title: ''
  type: Conformance
  url: conformance/myself-md-conformance.yml
- group: agent
  href: https://artifacts.apis.io/myself-md/llms/myself-md-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myself-md-llms.txt
- group: agent
  href: https://artifacts.apis.io/myself-md/well-known/myself-md-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myself-md-well-known.yml
- group: other
  href: https://artifacts.apis.io/myself-md/hosts/myself-md-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myself-md-hosts.yml
- group: other
  href: https://artifacts.apis.io/myself-md/vendors/myself-md-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myself-md-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://myself.md/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/CodyBontecou/myself.md#run-locally
- group: docs
  title: ''
  type: APIReference
  url: https://myself.md/docs/reference
- group: auth
  href: https://artifacts.apis.io/myself-md/security/myself-md-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myself-md-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myself.md/
- group: docs
  title: ''
  type: Documentation
  url: https://myself.md/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://myself.md/pricing
- group: operate
  title: ''
  type: FAQ
  url: https://myself.md/faq
- group: company
  title: ''
  type: About
  url: https://myself.md/about
- group: operate
  title: ''
  type: Contact
  url: https://myself.md/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myself.md/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myself.md/terms
created: '2026-11-18'
description: myself.md is an open-source iOS and Android app that lets users export selected health, screen time, and location data to files they control. The data can be queried by AI assistants through the MCP, enabling personalized insights while keeping user consent and privacy central. The app supports custom export profiles, multiple destinations, and integrates with a JavaScript SDK for developers.
image: https://myself.md/dashboard/favicon.png
jsonld:
- class_count: 1
  name: Myself Md Context
  property_count: 1
  slug: myself-md-context
layout: provider
modified: '2026-11-18'
name: myself.md
nav: Providers
network: true
overview: 'myself.md publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Blog API, Dataset Catalog API, and Queries API. Tagged areas include Health, Personal Data, Mobile App, Open Source, and AI Integration.


  The myself.md catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  myself.md''s developer surface includes authentication, engineering blog, getting-started guide, API reference, documentation, pricing, FAQ, and 18 more developer resources.'
plans:
- name: myself.md Plans Pricing
  plan_count: 3
  slug: myself-md-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: myself.md API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: myself-md-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.04
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 58.4
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: myself.md Authentication
  slug: myself-md-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: myself.md Domain Security
  slug: myself-md-domain-security
  summary_line: TLSv1.3 · DMARC
slug: myself-md
tags:
- Health
- Personal Data
- Mobile App
- Open Source
- AI Integration
website: https://myself.md/
---
