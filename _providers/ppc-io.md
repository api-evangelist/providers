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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'PPC.io API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: PPC.io API
  slug: ppc-io-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/ppc-io/capabilities/ppc-io-capability-edges.yml
  title: PPC.io Business Capability Map
  type: CapabilityMap
  url: capabilities/ppc-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/ppc-io/plans/ppc-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ppc-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ppc-io/rules/ppc-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ppc-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ppc-io/json-ld/ppc-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ppc-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ppc-io/vocabulary/ppc-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ppc-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ppc-io/data-model/ppc-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ppc-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ppc-io/authentication/ppc-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ppc-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/ppc-io/conformance/ppc-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ppc-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ppc-io/llms/ppc-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ppc-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/ppc-io/well-known/ppc-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ppc-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ppc-io/hosts/ppc-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ppc-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ppc-io/vendors/ppc-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ppc-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://ppc.io/security
- group: start
  title: ''
  type: Login
  url: https://postclick.ppc.io/login
- group: auth
  href: https://artifacts.apis.io/ppc-io/security/ppc-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ppc-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ppc.io/
- group: docs
  title: ''
  type: Documentation
  url: https://ppc.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ppc.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ppc.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ppc.io/terms
- group: operate
  title: ''
  type: Contact
  url: https://ppc.io/contact
- group: company
  title: ''
  type: Blog
  url: https://ppc.io/blog
coverage:
  checked: '2026-11-21'
  detail: The provider website and pages are reachable but no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications were found.
  evidence:
  - status: 200
    url: https://ppc.io
  - status: 0
    url: https://api.ppc.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PPC.io provides AI‑powered software for managing Google Ads and building landing pages, including the Postclick landing page builder and PPC.io Agents that automate repeat PPC tasks. It also offers a managed PPC agency service that runs Google Ads, landing pages, tracking and reporting for brands and agencies at a flat fee of $3,000 per month, regardless of ad spend. Clients own all builds and there is no long‑term contract.
json_schemas:
- name: PostFunctionsV1ApiPagesAuditsRequest
  property_count: 1
  slug: ppc-io-post-functions-v1-api-pages-audits-request
- name: PostFunctionsV1ApiPagesBuildsRequest
  property_count: 2
  slug: ppc-io-post-functions-v1-api-pages-builds-request
- name: PostFunctionsV1ApiPagesConceptsRequest
  property_count: 2
  slug: ppc-io-post-functions-v1-api-pages-concepts-request
jsonld:
- class_count: 3
  name: Ppc Io Context
  property_count: 4
  slug: ppc-io-context
layout: provider
modified: '2026-11-21'
name: PPC.io
nav: Providers
network: true
overview: 'PPC.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, PPC, Landing Page Builder, Agency Services, and Google Ads.


  The PPC.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PPC.io''s developer surface includes authentication, documentation, pricing, engineering blog, and 18 more developer resources.'
plans:
- name: PPC.io Plans Pricing
  plan_count: 3
  slug: ppc-io-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: PPC.io API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: ppc-io-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 32.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.67
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 23.3
    discoverability: 60.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PPC.io Authentication
  slug: ppc-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PPC.io Domain Security
  slug: ppc-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: ppc-io
tags:
- Artificial Intelligence
- PPC
- Landing Page Builder
- Agency Services
- Google Ads
website: https://ppc.io/
---
