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
  score: 21.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: The Wheel Atlas Agentic Access
  operation_count: 4
  slug: thewheelatlas-com-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://thewheelatlas.com
  baseurl_source: declared
  description: The Mcp API from The Wheel Atlas — 4 operation(s) for mcp.
  name: The Wheel Atlas MCP API
  slug: thewheelatlas-com-mcp-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/thewheelatlas-com/agentic-access/thewheelatlas-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thewheelatlas-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/thewheelatlas-com/rules/thewheelatlas-com-rules.yml
  title: ''
  type: Spectral
  url: rules/thewheelatlas-com-rules.yml
- group: design
  href: https://artifacts.apis.io/thewheelatlas-com/json-ld/thewheelatlas-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thewheelatlas-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/thewheelatlas-com/vocabulary/thewheelatlas-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thewheelatlas-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/thewheelatlas-com/data-model/thewheelatlas-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thewheelatlas-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/thewheelatlas-com/errors/thewheelatlas-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thewheelatlas-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thewheelatlas-com/conformance/thewheelatlas-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thewheelatlas-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thewheelatlas-com/llms/thewheelatlas-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thewheelatlas-com-llms.txt
- group: other
  href: https://artifacts.apis.io/thewheelatlas-com/hosts/thewheelatlas-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thewheelatlas-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thewheelatlas-com/vendors/thewheelatlas-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thewheelatlas-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thewheelatlas.com/privacy
- group: auth
  href: https://artifacts.apis.io/thewheelatlas-com/security/thewheelatlas-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thewheelatlas-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thewheelatlas.com/
created: '2026-11-26'
description: The Wheel Atlas is a free, open database of over 2,700 cycling wheelsets, offering real‑time pricing in USD, EUR, GBP and AUD, along with UCI approval status. It provides a public, no‑auth API for agents and developers to search wheel specifications, prices, and regulatory data.
image: https://thewheelatlas.com/og/site.png
json_schemas:
- name: Wheel
  property_count: 29
  slug: thewheelatlas-com-wheel
jsonld:
- class_count: 2
  name: Thewheelatlas Com Context
  property_count: 7
  slug: thewheelatlas-com-context
layout: provider
modified: '2026-11-26'
name: The Wheel Atlas
nav: Providers
network: true
overview: 'The Wheel Atlas publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: MCP API. Tagged areas include Bicycle Wheels, Database, Retail, and UCI Approval.


  The The Wheel Atlas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: The Wheel Atlas API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: thewheelatlas-com-rules
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.64
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 61.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: The Wheel Atlas Domain Security
  slug: thewheelatlas-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thewheelatlas-com
tags:
- Bicycle Wheels
- Database
- Retail
- UCI Approval
website: https://thewheelatlas.com/
---
