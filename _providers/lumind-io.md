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
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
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
  score: 6.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Lumind Agentic Access
  operation_count: 5
  slug: lumind-io-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- description: Programmatic surface for AI agents to run GEO/SEO citation scans.
  name: Lumind Agent API
  slug: lumind-agent-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/lumind-io/agentic-access/lumind-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lumind-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lumind-io/rules/lumind-io-rules.yml
  title: ''
  type: Spectral
  url: rules/lumind-io-rules.yml
- group: design
  href: https://artifacts.apis.io/lumind-io/json-ld/lumind-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lumind-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/lumind-io/vocabulary/lumind-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lumind-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lumind-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lumind-io/data-model/lumind-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lumind-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/lumind-io/conventions/lumind-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lumind-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/lumind-io/conventions/lumind-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lumind-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/lumind-io/errors/lumind-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lumind-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lumind-io/conformance/lumind-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lumind-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lumind-io/llms/lumind-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lumind-io-llms.txt
- group: other
  href: https://artifacts.apis.io/lumind-io/hosts/lumind-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumind-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/lumind-io/authentication/lumind-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lumind-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lumind-io/security/lumind-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumind-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lumind.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lumind.io/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumind.io/legal/privacy/
- group: operate
  title: ''
  type: Support
  url: https://lumind.io/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://lumind.io/shop/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://lumind.io/v1/openapi.json
  - status: 401
    url: https://lumind.io/mcp
  - status: 200
    url: https://lumind.io/
  reason: partner-login
  state: gated
created: '2026-11-17'
description: Lumind provides managed AI services that automate and enhance customer interactions, support, and content creation. Their platform offers AI‑driven visibility audits, multilingual support agents, social media management, data intelligence, translation, AI gateway access, and website generation. Services are delivered end‑to‑end with human oversight, operating across 18 languages and integrating with leading AI models to boost efficiency and reduce costs for businesses.
jsonld:
- class_count: 5
  name: Lumind Io Context
  property_count: 15
  slug: lumind-io-context
layout: provider
modified: '2026-11-17'
name: Lumind
nav: Providers
network: true
overview: 'Lumind is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Managed Service, Automation, Multilingual, and Customer Service.


  The Lumind catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lumind''s developer surface includes authentication, support, pricing, and 16 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Lumind API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: lumind-io-rules
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 22.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.02
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 17.5
    developer_ergonomics: 18.0
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lumind-io/lumind-io-2026-12-08T225550.png
security:
- kind: authentication
  name: Lumind Authentication
  slug: lumind-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lumind Domain Security
  slug: lumind-io-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 1
skills:
- name: lumind-io-run-agent-scan
  slug: lumind-io-run-agent-scan
  url: https://artifacts.apis.io/lumind-io/skills/lumind-io-run-agent-scan.md
slug: lumind-io
tags:
- Artificial Intelligence
- Managed Service
- Automation
- Multilingual
- Customer Service
website: https://lumind.io/
---
