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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://hyperion.api.synmax.com
  baseurl_source: declared
  description: 'SynMax (Leviaton) API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: SynMax (Leviaton) API
  slug: synmax-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/synmax/rules/synmax-rules.yml
  title: ''
  type: Spectral
  url: rules/synmax-rules.yml
- group: design
  href: https://artifacts.apis.io/synmax/json-ld/synmax-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/synmax-context.jsonld
- group: design
  href: https://artifacts.apis.io/synmax/vocabulary/synmax-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/synmax-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/synmax/data-model/synmax-data-model.yml
  title: ''
  type: DataModel
  url: data-model/synmax-data-model.yml
- group: design
  href: https://artifacts.apis.io/synmax/conformance/synmax-conformance.yml
  title: ''
  type: Conformance
  url: conformance/synmax-conformance.yml
- group: other
  href: https://artifacts.apis.io/synmax/hosts/synmax-hosts.yml
  title: ''
  type: Hosts
  url: hosts/synmax-hosts.yml
- group: other
  href: https://artifacts.apis.io/synmax/vendors/synmax-vendors.yml
  title: ''
  type: Vendors
  url: vendors/synmax-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apidocs.synmax.com/pages/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://synmax.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://synmax.com/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.synmax.com/production_studio/setup.html
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.synmax.com/
- group: auth
  href: https://artifacts.apis.io/synmax/security/synmax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synmax-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.synmax.com/
created: '2026-11-09'
description: SynMax (Leviaton) provides satellite‑derived intelligence for maritime and energy markets, turning raw imagery, AI analytics, and proprietary data into verified, actionable insights. Their products include Theia for vessel detection and spoofing, Hyperion for US oil & gas production, Vulcan for power and datacenter build‑outs, and BasinIQ for asset‑level monitoring. SynMax serves professionals needing ground‑truth intelligence to inform critical decisions across oceans and energy sectors.
json_schemas:
- name: GetV3RegionsResponse
  property_count: 4
  slug: synmax-get-v3-regions-response
- name: GetV3TilsResponse
  property_count: 7
  slug: synmax-get-v3-tils-response
- name: PostV3FraccrewsResponse
  property_count: 11
  slug: synmax-post-v3-fraccrews-response
- name: PostV3RigsResponse
  property_count: 9
  slug: synmax-post-v3-rigs-response
- name: PostV3WellsResponse
  property_count: 19
  slug: synmax-post-v3-wells-response
- name: PostV4GlossaryRequest
  property_count: 2
  slug: synmax-post-v4-glossary-request
jsonld:
- class_count: 6
  name: Synmax Context
  property_count: 29
  slug: synmax-context
layout: provider
modified: '2026-11-09'
name: SynMax (Leviaton)
nav: Providers
network: true
overview: 'SynMax (Leviaton) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Maritime Intelligence, Energy Intelligence, Satellite Data, AI Analytics, and Vessel Tracking.


  The SynMax (Leviaton) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SynMax (Leviaton)''s developer surface includes getting-started guide, documentation, and 12 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: SynMax (Leviaton) API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: synmax-rules
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 13.2
      score: 12.0
      weight: 0.15
    base: 23.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.37
  coverage:
    artifact_dirs: 15
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.4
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
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SynMax (Leviaton) Domain Security
  slug: synmax-domain-security
  summary_line: TLSv1.3 · DMARC
slug: synmax
tags:
- Maritime Intelligence
- Energy Intelligence
- Satellite Data
- AI Analytics
- Vessel Tracking
- Oil & Gas Monitoring
website: https://www.synmax.com/
---
