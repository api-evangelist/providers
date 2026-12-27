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
  band: human-only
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Programación Siemens services, referenced in the MCP documentation.
  name: Programación Siemens API
  slug: programaci-n-siemens
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/programacionsiemens-com/security/programacionsiemens-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/programacionsiemens-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/programacionsiemens-com/llms/programacionsiemens-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/programacionsiemens-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/programacionsiemens-com/well-known/programacionsiemens-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/programacionsiemens-com-security.txt
- group: agent
  href: https://artifacts.apis.io/programacionsiemens-com/well-known/programacionsiemens-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/programacionsiemens-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/programacionsiemens-com/hosts/programacionsiemens-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/programacionsiemens-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/programacionsiemens-com/vendors/programacionsiemens-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/programacionsiemens-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://programacionsiemens.com/aviso-legal
- group: auth
  href: https://artifacts.apis.io/programacionsiemens-com/security/programacionsiemens-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/programacionsiemens-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/programacionsiemens-com/security/programacionsiemens-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/programacionsiemens-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://programacionsiemens.com/
coverage:
  checked: '2026-11-22'
  detail: Documentation exists at https://programacionsiemens.com/mcp but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://programacionsiemens.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Programación Siemens offers online courses and tutorials for Siemens PLCs, TIA Portal, and industrial automation. Since 2012 it provides video lessons, downloadable examples, and instructor support to learners worldwide, covering topics like ladder logic, AWL, SCL, HMI, and Python integration with Siemens hardware.
image: https://programacionsiemens.com/assets/og-default.jpg
layout: provider
modified: '2026-11-21'
name: Programación Siemens
nav: Providers
network: true
overview: Programación Siemens is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Automation, PLC, Siemens, and Online Courses.
random_paper: 2
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 18.4
      score: 17.0
      weight: 0.15
    base: 10.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.23
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Programación Siemens Domain Security
  slug: programacionsiemens-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Programación Siemens Vulnerability Disclosure
  slug: programacionsiemens-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: programacionsiemens-com
tags:
- Education
- Automation
- PLC
- Siemens
- Online Courses
website: https://programacionsiemens.com/
---
