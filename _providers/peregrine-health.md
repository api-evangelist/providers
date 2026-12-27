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
    operation_distinctiveness: mostly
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
  score: 39.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Peregrine Health Agentic Access
  operation_count: 55
  slug: peregrine-health-agentic-access
  summary_line: 55 operations · 4 acting
api_count: 2
apis:
- baseURL: https://api.learnos.peregrinehealth.com
  baseurl_source: declared
  description: The aircall API from Peregrine Health, for aircall.
  name: Peregrine Health Aircall API
  slug: peregrine-health-aircall-api
- baseURL: https://api.learnos.peregrinehealth.com
  baseurl_source: declared
  description: The Health API from Peregrine Health, for health.
  name: Peregrine Health Health API
  slug: peregrine-health-health-api
- baseURL: https://api.learnos.peregrinehealth.com
  baseurl_source: declared
  description: The mcp API from Peregrine Health, for mcp.
  name: Peregrine Health MCP API
  slug: peregrine-health-mcp-api
- baseURL: https://api.learnos.peregrinehealth.com
  baseurl_source: declared
  description: The Metrics API from Peregrine Health, for metrics.
  name: Peregrine Health Metrics API
  slug: peregrine-health-metrics-api
- baseURL: https://api.learnos.peregrinehealth.com
  baseurl_source: declared
  description: The Peregrine Partner Operations API API from Peregrine Health, for peregrine partner operations api.
  name: Peregrine Health Peregrine Partner Operations API
  slug: peregrine-health-peregrine-partner-operations-api-api
- baseURL: https://api.learnos.peregrinehealth.com
  baseurl_source: declared
  description: The Peregrine Scheduling API API from Peregrine Health, for peregrine scheduling api.
  name: Peregrine Health Peregrine Scheduling API
  slug: peregrine-health-peregrine-scheduling-api-api
- baseURL: https://api.learnos.peregrinehealth.com
  baseurl_source: declared
  description: The Webhooks API from Peregrine Health, for webhooks.
  name: Peregrine Health Webhooks API
  slug: peregrine-health-webhooks-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/peregrine-health/agentic-access/peregrine-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/peregrine-health-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/peregrine-health/rules/peregrine-health-rules.yml
  title: ''
  type: Spectral
  url: rules/peregrine-health-rules.yml
- group: design
  href: https://artifacts.apis.io/peregrine-health/json-ld/peregrine-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/peregrine-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/peregrine-health/vocabulary/peregrine-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peregrine-health-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/peregrine-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/peregrine-health/data-model/peregrine-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/peregrine-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/peregrine-health/errors/peregrine-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/peregrine-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/peregrine-health/conformance/peregrine-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peregrine-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peregrine-health/well-known/peregrine-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peregrine-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/peregrine-health/hosts/peregrine-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peregrine-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/peregrine-health/vendors/peregrine-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/peregrine-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/peregrine-health/authentication/peregrine-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peregrine-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/peregrine-health/security/peregrine-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peregrine-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peregrinehealth.com/
created: '2026-12-18'
description: Peregrine Health partners with community health centers, including FQHCs and RHCs, to expand access to behavioral health care in rural and underserved communities across the United States. The company operates as a behavioral health operating partner, supporting over 300 clinic locations in 13 states, delivering approximately 150,000 annual visits. Its mission is to improve mental health outcomes by integrating behavioral health services into primary care settings, leveraging technology and collaborative care models to address gaps in care.
jsonld:
- class_count: 2
  name: Peregrine Health Context
  property_count: 4
  slug: peregrine-health-context
layout: provider
modified: '2026-12-18'
name: Peregrine Health
nav: Providers
network: true
overview: 'Peregrine Health publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Aircall API, Health API, MCP API, and 4 more. Tagged areas include Company, Healthcare, Behavioral Health, and Community Health.


  The Peregrine Health catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Peregrine Health''s developer surface includes authentication and 13 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Peregrine Health API Rules
  rule_count: 41
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 3
  slug: peregrine-health-rules
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 12.1
      score: 10.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 21.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.07
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 45.1
    developer_ergonomics: 13.4
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Peregrine Health Authentication
  slug: peregrine-health-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Peregrine Health Domain Security
  slug: peregrine-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: peregrine-health-mcp-token-flow
  slug: peregrine-health-mcp-token-flow
  url: https://artifacts.apis.io/peregrine-health/skills/peregrine-health-mcp-token-flow.md
slug: peregrine-health
tags:
- Company
- Healthcare
- Behavioral Health
- Community Health
website: https://peregrinehealth.com/
---
