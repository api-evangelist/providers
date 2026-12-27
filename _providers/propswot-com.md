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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: partial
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
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: PropSWOT Agentic Access
  operation_count: 16
  slug: propswot-com-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 1
apis:
- baseURL: https://pm.propswot.com
  baseurl_source: declared
  description: The Gpt API from PropSWOT — 16 operation(s) for gpt.
  name: PropSWOT Gpt API
  slug: propswot-com-gpt-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/propswot-com/agentic-access/propswot-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/propswot-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/propswot-com/rules/propswot-com-rules.yml
  title: ''
  type: Spectral
  url: rules/propswot-com-rules.yml
- group: design
  href: https://artifacts.apis.io/propswot-com/json-ld/propswot-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/propswot-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/propswot-com/vocabulary/propswot-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/propswot-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/propswot-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/propswot-com/data-model/propswot-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/propswot-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/propswot-com/errors/propswot-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/propswot-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/propswot-com/conformance/propswot-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/propswot-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/propswot-com/hosts/propswot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/propswot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/propswot-com/vendors/propswot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/propswot-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/propswot-com/authentication/propswot-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/propswot-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/propswot-com/security/propswot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propswot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://propswot.com/
created: '2026-11-22'
description: PropSWOT provides AI‑powered property maintenance triage and dispatch, helping property managers reduce costs and improve response times. The platform integrates with major property management software such as Buildium, Yardi, and AppFolio, offering automated coordination from request to completion. It aims to cut unnecessary service calls, lower truck‑roll expenses, and streamline vendor‑tenant communication, delivering measurable savings and efficiency for large portfolios.
image: https://propswot.com/og-image.jpg
json_schemas:
- name: ConfirmationResponse
  property_count: 5
  slug: propswot-com-confirmation-response
jsonld:
- class_count: 2
  name: Propswot Com Context
  property_count: 6
  slug: propswot-com-context
layout: provider
modified: '2026-11-22'
name: PropSWOT
nav: Providers
network: true
overview: 'PropSWOT publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Gpt API. Tagged areas include Property Management, Artificial Intelligence, Automation, Maintenance, and Software-as-a-Service.


  The PropSWOT catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PropSWOT''s developer surface includes authentication and 12 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: PropSWOT API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: propswot-com-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.35
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 66.4
    developer_ergonomics: 17.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PropSWOT Authentication
  slug: propswot-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PropSWOT Domain Security
  slug: propswot-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: propswot-com-tools
  slug: propswot-com-tools
  url: https://artifacts.apis.io/propswot-com/skills/propswot-com-tools.md
slug: propswot-com
tags:
- Property Management
- Artificial Intelligence
- Automation
- Maintenance
- Software-as-a-Service
website: https://propswot.com/
---
