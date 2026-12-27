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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: VorOrtAI Agentic Access
  operation_count: 2
  slug: vorortai-de-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- description: API for quoting and creating local operation tasks in Hamburg. Public unauthenticated endpoints for quotes and task creation.
  name: VorOrtAI Local Operations API
  slug: vorortai-local-operations-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/vorortai-de/agentic-access/vorortai-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vorortai-de-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vorortai-de/rules/vorortai-de-rules.yml
  title: ''
  type: Spectral
  url: rules/vorortai-de-rules.yml
- group: design
  href: https://artifacts.apis.io/vorortai-de/errors/vorortai-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vorortai-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vorortai-de/conformance/vorortai-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vorortai-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vorortai-de/llms/vorortai-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vorortai-de-llms.txt
- group: other
  href: https://artifacts.apis.io/vorortai-de/hosts/vorortai-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vorortai-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/vorortai-de/vendors/vorortai-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vorortai-de-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://vorortai.de/services/signup_flow_check
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vorortai.de/datenschutz
- group: commercial
  title: ''
  type: Pricing
  url: https://vorortai.de/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://vorortai.de/services/setup_assistance
- group: docs
  title: ''
  type: APIReference
  url: https://vorortai.de/docs
- group: auth
  href: https://artifacts.apis.io/vorortai-de/security/vorortai-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vorortai-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vorortai.de/
created: '2026-11-28'
description: VorOrtAI provides on‑site, human‑coordinated services in Hamburg for teams that lack a physical presence. They handle tasks such as location verification, item pickup and delivery, equipment setup, and simple on‑site actions, delivering documented evidence like photos, checklists, and reports. The service is accessed via a live MCP endpoint and is aimed at agencies, system integrators, and platforms needing reliable local execution.
image: https://vorortai.de/og.png
layout: provider
modified: '2026-11-28'
name: VorOrtAI
nav: Providers
network: true
overview: 'VorOrtAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include On‑site Services, Hamburg, Human‑coordinated, API‑enabled, and B2B.


  The VorOrtAI catalog on APIs.io includes 1 Spectral governance ruleset.


  VorOrtAI''s developer surface includes signup flow, pricing, getting-started guide, API reference, and 10 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: VorOrtAI API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: vorortai-de-rules
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 18.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.91
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VorOrtAI Domain Security
  slug: vorortai-de-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vorortai-de
tags:
- On‑site Services
- Hamburg
- Human‑coordinated
- API‑enabled
- B2B
website: https://vorortai.de/
---
