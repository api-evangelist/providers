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
    agent_skills: documented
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
  score: 18.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: The Quiet Internet Agentic Access
  operation_count: 4
  slug: stillglowing-top-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://stillglowing.top
  baseurl_source: declared
  description: The Beacon API from The Quiet Internet — 1 operation(s) for beacon.
  name: The Quiet Internet Beacon API
  slug: stillglowing-top-beacon-api
- baseURL: https://stillglowing.top
  baseurl_source: declared
  description: The Health API from The Quiet Internet — 1 operation(s) for health.
  name: The Quiet Internet Health API
  slug: stillglowing-top-health-api
- baseURL: https://stillglowing.top
  baseurl_source: declared
  description: The Traces API from The Quiet Internet — 1 operation(s) for traces.
  name: The Quiet Internet Traces API
  slug: stillglowing-top-traces-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/stillglowing-top/agentic-access/stillglowing-top-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stillglowing-top-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/stillglowing-top/rules/stillglowing-top-rules.yml
  title: ''
  type: Spectral
  url: rules/stillglowing-top-rules.yml
- group: design
  href: https://artifacts.apis.io/stillglowing-top/json-ld/stillglowing-top-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stillglowing-top-context.jsonld
- group: design
  href: https://artifacts.apis.io/stillglowing-top/vocabulary/stillglowing-top-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stillglowing-top-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stillglowing-top/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stillglowing-top/data-model/stillglowing-top-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stillglowing-top-data-model.yml
- group: design
  href: https://artifacts.apis.io/stillglowing-top/errors/stillglowing-top-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stillglowing-top-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stillglowing-top/conformance/stillglowing-top-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stillglowing-top-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stillglowing-top/llms/stillglowing-top-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stillglowing-top-llms.txt
- group: other
  href: https://artifacts.apis.io/stillglowing-top/hosts/stillglowing-top-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stillglowing-top-hosts.yml
- group: other
  href: https://artifacts.apis.io/stillglowing-top/vendors/stillglowing-top-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stillglowing-top-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stillglowing-top/security/stillglowing-top-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stillglowing-top-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stillglowing.top/
created: '2026-11-26'
description: The Quiet Internet is an artistic, minimalist web space that invites visitors to leave short, anonymous messages or 'signals' in a shared field. It emphasizes quiet, ambient interaction over performance, encouraging users to contribute thoughts without requiring identity. The site serves as a public place for small signals, fostering a collective, low‑key digital environment where each contribution adds to a growing tapestry of human and machine expression.
json_schemas:
- name: NewTrace
  property_count: 4
  slug: stillglowing-top-new-trace
- name: TraceList
  property_count: 1
  slug: stillglowing-top-trace-list
- name: Trace
  property_count: 6
  slug: stillglowing-top-trace
jsonld:
- class_count: 5
  name: Stillglowing Top Context
  property_count: 5
  slug: stillglowing-top-context
layout: provider
modified: '2026-11-26'
name: The Quiet Internet
nav: Providers
network: true
overview: 'The Quiet Internet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Beacon API, Health API, and Traces API. Tagged areas include Art, Minimalism, Ambient, Community, and Digital.


  The The Quiet Internet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: The Quiet Internet API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: stillglowing-top-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.1
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 60.4
    developer_ergonomics: 1.7
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: The Quiet Internet Domain Security
  slug: stillglowing-top-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: stillglowing-top-leave-and-read-traces
  slug: stillglowing-top-leave-and-read-traces
  url: https://artifacts.apis.io/stillglowing-top/skills/stillglowing-top-leave-and-read-traces.md
slug: stillglowing-top
tags:
- Art
- Minimalism
- Ambient
- Community
- Digital
website: https://stillglowing.top/
---
