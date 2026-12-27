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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Vamos Alicante Agentic Access
  operation_count: 41
  slug: vamosalicante-com-agentic-access
  summary_line: 41 operations
api_count: 1
apis:
- baseURL: https://vamosalicante.com
  baseurl_source: declared
  description: The Public API from Vamos Alicante, for public.
  name: Vamos Alicante Public API
  slug: vamosalicante-com-public-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/vamosalicante-com/capabilities/vamosalicante-com-capability-edges.yml
  title: Vamos Alicante Business Capability Map
  type: CapabilityMap
  url: capabilities/vamosalicante-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vamosalicante-com/agentic-access/vamosalicante-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vamosalicante-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vamosalicante-com/rules/vamosalicante-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vamosalicante-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vamosalicante-com/json-ld/vamosalicante-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vamosalicante-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vamosalicante-com/vocabulary/vamosalicante-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vamosalicante-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vamosalicante-com/data-model/vamosalicante-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vamosalicante-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/vamosalicante-com/errors/vamosalicante-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vamosalicante-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vamosalicante-com/conformance/vamosalicante-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vamosalicante-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vamosalicante-com/llms/vamosalicante-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vamosalicante-com-llms.txt
- group: other
  href: https://artifacts.apis.io/vamosalicante-com/hosts/vamosalicante-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vamosalicante-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vamosalicante-com/vendors/vamosalicante-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vamosalicante-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vamosalicante.com/legal/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vamosalicante.com/legal/privacidad
- group: auth
  href: https://artifacts.apis.io/vamosalicante-com/security/vamosalicante-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vamosalicante-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vamosalicante.com/
- group: docs
  title: ''
  type: Documentation
  url: https://vamosalicante.com/data-methodology
- group: docs
  title: ''
  type: APIReference
  url: https://vamosalicante.com/for-agents
- group: start
  title: ''
  type: GettingStarted
  url: https://vamosalicante.com/preview/reservas-test
created: '2026-11-27'
description: Vamos Alicante is a local guide for the city of Alicante, Spain, providing real‑time public transport data, parking availability, beach information, health services, events, restaurants, nightlife and tourism details. The platform aggregates official and proprietary sources, offering a searchable interface and API‑ready data for agents and developers.
image: https://vamosalicante.com/icon-512.png
json_schemas:
- name: Envelope
  property_count: 19
  slug: vamosalicante-com-envelope
jsonld:
- class_count: 4
  name: Vamosalicante Com Context
  property_count: 35
  slug: vamosalicante-com-context
layout: provider
modified: '2026-11-27'
name: Vamos Alicante
nav: Providers
network: true
overview: 'Vamos Alicante publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Company.


  The Vamos Alicante catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vamos Alicante''s developer surface includes documentation, API reference, getting-started guide, and 15 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Vamos Alicante API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 3
  slug: vamosalicante-com-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    base: 37.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.39
  coverage:
    artifact_dirs: 17
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 48.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 65.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Vamos Alicante Domain Security
  slug: vamosalicante-com-domain-security
  summary_line: TLSv1.3
slug: vamosalicante-com
tags:
- Company
website: https://vamosalicante.com/
---
