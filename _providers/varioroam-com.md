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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    openapi_examples: verified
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
  score: 25.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: varioroam Agentic Access
  operation_count: 2
  slug: varioroam-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://varioroam.com/wp-json/varioroam
  baseurl_source: declared
  description: varioroam eSIM configurator API
  name: varioroam eSIM configurator
  slug: varioroam-esim-configurator
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/varioroam-com/agentic-access/varioroam-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/varioroam-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/varioroam-com/rules/varioroam-com-rules.yml
  title: ''
  type: Spectral
  url: rules/varioroam-com-rules.yml
- group: design
  href: https://artifacts.apis.io/varioroam-com/json-ld/varioroam-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/varioroam-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/varioroam-com/vocabulary/varioroam-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/varioroam-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/varioroam-com/data-model/varioroam-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/varioroam-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/varioroam-com/security/varioroam-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/varioroam-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/varioroam-com/errors/varioroam-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/varioroam-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/varioroam-com/conformance/varioroam-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/varioroam-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/varioroam-com/llms/varioroam-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/varioroam-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/varioroam-com/well-known/varioroam-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/varioroam-com-security.txt
- group: agent
  href: https://artifacts.apis.io/varioroam-com/well-known/varioroam-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/varioroam-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/varioroam-com/hosts/varioroam-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/varioroam-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/varioroam-com/vendors/varioroam-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/varioroam-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/varioroam-com/security/varioroam-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/varioroam-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/varioroam-com/security/varioroam-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/varioroam-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://varioroam.com/
- group: docs
  title: ''
  type: Documentation
  url: https://varioroam.com/en-us/
- group: docs
  title: ''
  type: APIReference
  url: https://varioroam.com/wp-json/varioroam/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://varioroam.com/en-us/
- group: operate
  title: ''
  type: Support
  url: https://varioroam.com/en-us/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://varioroam.com/en-us/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://varioroam.com/en-us/privacy/
created: '2026-11-27'
description: Varioroam provides a prepaid travel eSIM service that lets users customize data, days, and network selection for trips to over 180 countries. Users can purchase a single‑use eSIM, set gigabytes and duration, and enjoy hotspot capability. The brand is part of ibiPoint Ltd, registered in the United Kingdom, and operates worldwide with partnerships across major carriers.
image: https://varioroam.com/assets/OG-varioroam.png
json_schemas:
- name: JsonRpcRequest
  property_count: 2
  slug: varioroam-com-json-rpc-request
- name: JsonRpcResponse
  property_count: 0
  slug: varioroam-com-json-rpc-response
jsonld:
- class_count: 1
  name: Varioroam Com Context
  property_count: 2
  slug: varioroam-com-context
layout: provider
modified: '2026-11-27'
name: varioroam
nav: Providers
network: true
overview: 'varioroam is listed with 1 API on the [APIs.io](https://apis.io/) network: eSIM configurator. Tagged areas include Travel, eSIM, Prepaid, Mobile Data, and International.


  The varioroam catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  varioroam''s developer surface includes documentation, API reference, getting-started guide, support, and 18 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: varioroam API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: varioroam-com-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.35
  coverage:
    artifact_dirs: 18
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 22.8
    developer_ergonomics: 29.1
    discoverability: 83.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: varioroam Domain Security
  slug: varioroam-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: varioroam Vulnerability Disclosure
  slug: varioroam-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: varioroam-com
tags:
- Travel
- eSIM
- Prepaid
- Mobile Data
- International
website: https://varioroam.com/
---
