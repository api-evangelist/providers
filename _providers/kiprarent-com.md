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
    agent_skills: partial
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Kipra Rent A Car Agentic Access
  operation_count: 6
  slug: kiprarent-com-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://www.kiprarent.com
  baseurl_source: declared
  description: The Public API from Kipra Rent A Car — 6 operation(s) for public.
  name: Kipra Rent A Car Public API
  slug: kiprarent-com-public-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/kiprarent-com/capabilities/kiprarent-com-capability-edges.yml
  title: Kipra Rent A Car Business Capability Map
  type: CapabilityMap
  url: capabilities/kiprarent-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kiprarent-com/agentic-access/kiprarent-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kiprarent-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kiprarent-com/rules/kiprarent-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kiprarent-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kiprarent-com/json-ld/kiprarent-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kiprarent-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kiprarent-com/vocabulary/kiprarent-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kiprarent-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kiprarent-com/data-model/kiprarent-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kiprarent-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/kiprarent-com/errors/kiprarent-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kiprarent-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kiprarent-com/conformance/kiprarent-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kiprarent-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kiprarent-com/llms/kiprarent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kiprarent-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kiprarent-com/a2a/kiprarent-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kiprarent-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/kiprarent-com/well-known/kiprarent-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kiprarent-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kiprarent-com/hosts/kiprarent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kiprarent-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kiprarent-com/vendors/kiprarent-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kiprarent-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kiprarent.com/en/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kiprarent.com/en/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.kiprarent.com/blog/
- group: auth
  href: https://artifacts.apis.io/kiprarent-com/security/kiprarent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kiprarent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kiprarent.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://kiprarent.com/.well-known/agent-skills/index.json
created: '2026-11-14'
description: Kipra Rent A Car is a local car rental company based in Gazimağusa, Northern Cyprus. They offer transparent pricing, insurance inclusive rates, and free vehicle delivery to locations such as Mağusa, İskele, and Long Beach. The service operates without deposits or credit card requirements, providing cash, IBAN, or card payments. Their fleet includes automatic transmission cars with unlimited mileage, and they emphasize local expertise and modern, well‑maintained vehicles.
image: https://www.kiprarent.com/og-default.jpg
json_schemas:
- name: AvailableVehicle
  property_count: 13
  slug: kiprarent-com-available-vehicle
- name: CodedAnswer
  property_count: 2
  slug: kiprarent-com-coded-answer
jsonld:
- class_count: 2
  name: Kiprarent Com Context
  property_count: 15
  slug: kiprarent-com-context
layout: provider
modified: '2026-11-14'
name: Kipra Rent A Car
nav: Providers
network: true
overview: 'Kipra Rent A Car publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Company.


  The Kipra Rent A Car catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kipra Rent A Car''s developer surface includes engineering blog and 18 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Kipra Rent A Car API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: kiprarent-com-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 35.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.83
  coverage:
    artifact_dirs: 23
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 45.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 8.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 36.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/kiprarent-com/kiprarent-com-2026-12-08T222844.png
security:
- kind: domain-security
  name: Kipra Rent A Car Domain Security
  slug: kiprarent-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kiprarent-com
tags:
- Company
website: https://kiprarent.com/
---
