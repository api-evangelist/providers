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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Feasibly provides a REST API for accessing Australian planning data, as documented in the reference pages.
  name: Feasibly API
  slug: feasibly-api
- baseURL: https://mcp.feasibly.com.au
  baseurl_source: declared
  description: 'Feasibly API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Feasibly API
  slug: feasibly-com-au-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/feasibly-com-au/plans/feasibly-com-au-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/feasibly-com-au-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/feasibly-com-au/rules/feasibly-com-au-rules.yml
  title: ''
  type: Spectral
  url: rules/feasibly-com-au-rules.yml
- group: design
  href: https://artifacts.apis.io/feasibly-com-au/json-ld/feasibly-com-au-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/feasibly-com-au-context.jsonld
- group: design
  href: https://artifacts.apis.io/feasibly-com-au/vocabulary/feasibly-com-au-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/feasibly-com-au-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/feasibly-com-au/data-model/feasibly-com-au-data-model.yml
  title: ''
  type: DataModel
  url: data-model/feasibly-com-au-data-model.yml
- group: operate
  href: https://artifacts.apis.io/feasibly-com-au/changelog/feasibly-com-au-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/feasibly-com-au-changelog.yml
- group: auth
  href: https://artifacts.apis.io/feasibly-com-au/authentication/feasibly-com-au-authentication.yml
  title: ''
  type: Authentication
  url: authentication/feasibly-com-au-authentication.yml
- group: design
  href: https://artifacts.apis.io/feasibly-com-au/conformance/feasibly-com-au-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feasibly-com-au-conformance.yml
- group: agent
  href: https://artifacts.apis.io/feasibly-com-au/llms/feasibly-com-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feasibly-com-au-llms.txt
- group: agent
  href: https://artifacts.apis.io/feasibly-com-au/well-known/feasibly-com-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feasibly-com-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/feasibly-com-au/hosts/feasibly-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feasibly-com-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/feasibly-com-au/vendors/feasibly-com-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/feasibly-com-au-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feasibly.com.au/terms/
- group: start
  title: ''
  type: SignUp
  url: https://app.feasibly.com.au/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feasibly.com.au/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://feasibly.com.au/for/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://feasibly.com.au/docs/changelog/
- group: auth
  href: https://artifacts.apis.io/feasibly-com-au/security/feasibly-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feasibly-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feasibly.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://feasibly.com.au/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://feasibly.com.au/docs/api-reference/
- group: commercial
  title: ''
  type: Pricing
  url: https://feasibly.com.au/pricing/
- group: company
  title: ''
  type: Blog
  url: https://feasibly.com.au/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://feasibly.com.au/try-it/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://feasibly.com.au/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://feasibly.com.au/.well-known/skills/index.json
coverage:
  checked: '2026-11-07'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://feasibly.com.au/reference/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Feasibly provides Australian planning intelligence, aggregating zone, overlay and development‑control data from about 455 councils across seven states. Users can query via web, REST API, or MCP server, receiving source‑linked, confidence‑tagged answers with free tier lookups and paid plans for higher volumes.
image: https://feasibly.com.au/og/home.jpg
json_schemas:
- name: PostApiV1LookupRequest
  property_count: 1
  slug: feasibly-com-au-post-api-v1-lookup-request
jsonld:
- class_count: 1
  name: Feasibly Com Au Context
  property_count: 1
  slug: feasibly-com-au-context
layout: provider
modified: '2026-11-07'
name: Feasibly
nav: Providers
network: true
overview: 'Feasibly is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Planning, Real Estate, Data API, and Australia.


  The Feasibly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Feasibly''s developer surface includes changelog, authentication, signup flow, documentation, API reference, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Feasibly Plans Pricing
  plan_count: 6
  slug: feasibly-com-au-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Feasibly API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: feasibly-com-au-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 41.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.82
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 57.4
    discoverability: 75.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 41.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Feasibly Authentication
  slug: feasibly-com-au-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Feasibly Domain Security
  slug: feasibly-com-au-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: feasibly-com-au
tags:
- Company
- Planning
- Real Estate
- Data API
- Australia
website: https://feasibly.com.au/
---
