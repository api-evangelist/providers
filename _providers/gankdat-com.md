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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: gankdat Agentic Access
  operation_count: 36
  slug: gankdat-com-agentic-access
  summary_line: 36 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://gankdat.com
  baseurl_source: declared
  description: What changed since a date (register datasets)
  name: gankdat Changes API
  slug: gankdat-com-changes-api
- baseURL: https://gankdat.com
  baseurl_source: declared
  description: Dataset query endpoints
  name: gankdat Data API
  slug: gankdat-com-data-api
- baseURL: https://gankdat.com
  baseurl_source: declared
  description: Health and discovery
  name: gankdat Platform API
  slug: gankdat-com-platform-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/gankdat-com/capabilities/gankdat-com-capability-edges.yml
  title: gankdat Business Capability Map
  type: CapabilityMap
  url: capabilities/gankdat-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gankdat-com/agentic-access/gankdat-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gankdat-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gankdat-com/rules/gankdat-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gankdat-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gankdat-com/json-ld/gankdat-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gankdat-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gankdat-com/vocabulary/gankdat-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gankdat-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gankdat-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gankdat-com/data-model/gankdat-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gankdat-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/gankdat-com/errors/gankdat-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gankdat-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gankdat-com/conformance/gankdat-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gankdat-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gankdat-com/llms/gankdat-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gankdat-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gankdat-com/well-known/gankdat-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gankdat-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gankdat-com/hosts/gankdat-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gankdat-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gankdat-com/vendors/gankdat-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gankdat-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gankdat-com/authentication/gankdat-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gankdat-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gankdat-com/security/gankdat-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gankdat-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gankdat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://gankdat.com/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gankdat.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gankdat.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://gankdat.com/openapi.json
created: '2026-11-09'
description: gankdat provides UK & EU tenders, planning, company & compliance data as clean JSON via a REST + MCP API. Public sector data is aggregated, normalized and refreshed daily, offering endpoints for tenders, contract awards, planning and more, with a free tier and simple API‑key authentication.
jsonld:
- class_count: 1
  name: Gankdat Com Context
  property_count: 2
  slug: gankdat-com-context
layout: provider
modified: '2026-11-09'
name: gankdat
nav: Providers
network: true
overview: 'gankdat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Changes API, Data API, and Platform API. Tagged areas include Data, Government, United Kingdom, and EU.


  The gankdat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  gankdat''s developer surface includes authentication, documentation, API reference, and 17 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: gankdat API Rules
  rule_count: 62
  severity_counts:
    error: 51
    hint: 0
    info: 5
    warn: 6
  slug: gankdat-com-rules
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 13.3
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.53
  coverage:
    artifact_dirs: 21
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.4
    developer_ergonomics: 29.7
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 32.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gankdat-com/gankdat-com-2026-12-08T211357.png
security:
- kind: authentication
  name: gankdat Authentication
  slug: gankdat-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: gankdat Domain Security
  slug: gankdat-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: gankdat-com-create-checkout-flow
  slug: gankdat-com-create-checkout-flow
  url: https://artifacts.apis.io/gankdat-com/skills/gankdat-com-create-checkout-flow.md
slug: gankdat-com
tags:
- Data
- Government
- United Kingdom
- EU
website: https://gankdat.com/
---
