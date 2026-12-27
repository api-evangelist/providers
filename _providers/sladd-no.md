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
    consent_identity: false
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
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: sladd-no Agentic Access
  operation_count: 1
  slug: sladd-no-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://sladd.no/api
  baseurl_source: declared
  description: The Detect API from sladd-no — 1 operation(s) for detect.
  name: sladd-no Detect API
  slug: sladd-no-detect-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/sladd-no/capabilities/sladd-no-capability-edges.yml
  title: sladd-no Business Capability Map
  type: CapabilityMap
  url: capabilities/sladd-no-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/sladd-no/vocabulary/sladd-no-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sladd-no-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sladd-no/data-model/sladd-no-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sladd-no-data-model.yml
- group: agent
  href: https://artifacts.apis.io/sladd-no/agentic-access/sladd-no-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sladd-no-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sladd-no/rules/sladd-no-rules.yml
  title: ''
  type: Spectral
  url: rules/sladd-no-rules.yml
- group: design
  href: https://artifacts.apis.io/sladd-no/errors/sladd-no-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sladd-no-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sladd-no/conformance/sladd-no-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sladd-no-conformance.yml
- group: other
  href: https://artifacts.apis.io/sladd-no/hosts/sladd-no-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sladd-no-hosts.yml
- group: other
  href: https://artifacts.apis.io/sladd-no/vendors/sladd-no-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sladd-no-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sladd.no/vilkar
- group: start
  title: ''
  type: SignUp
  url: https://sladd.no/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sladd.no/personvern
- group: commercial
  title: ''
  type: Pricing
  url: https://sladd.no/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://sladd.no/docs/entra-id
- group: auth
  href: https://artifacts.apis.io/sladd-no/security/sladd-no-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sladd-no-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sladd.no/
created: '2026-11-24'
description: 'sladd-no is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://sladd.no/opengraph-image.png?9418b71be1cc9c07
json_schemas:
- name: DetectResponse
  property_count: 0
  slug: sladd-no-detect-response
layout: provider
modified: '2026-11-24'
name: sladd-no
nav: Providers
network: true
overview: 'sladd-no publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Detect API. Tagged areas include Company.


  The sladd-no catalog on APIs.io includes 1 Spectral governance ruleset.


  sladd-no''s developer surface includes signup flow, pricing, documentation, and 13 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: sladd-no API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: sladd-no-rules
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.72
  coverage:
    artifact_dirs: 16
    catalog_earned: 38.2
    catalog_earned_first_party: 0.0
    catalog_gap: 76.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 59.3
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.7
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
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: sladd-no Domain Security
  slug: sladd-no-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sladd-no
tags:
- Company
website: https://sladd.no/
---
