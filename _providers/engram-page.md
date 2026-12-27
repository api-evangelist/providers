---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Personal AI memory vault API
  name: Engram API
  slug: engram-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/engram-page/rules/engram-page-rules.yml
  title: ''
  type: Spectral
  url: rules/engram-page-rules.yml
- group: design
  href: https://artifacts.apis.io/engram-page/json-ld/engram-page-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/engram-page-context.jsonld
- group: design
  href: https://artifacts.apis.io/engram-page/vocabulary/engram-page-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/engram-page-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/engram-page/conformance/engram-page-conformance.yml
  title: ''
  type: Conformance
  url: conformance/engram-page-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/engram-page/plans/engram-page-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/engram-page-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/engram-page/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/engram-page/data-model/engram-page-data-model.yml
  title: ''
  type: DataModel
  url: data-model/engram-page-data-model.yml
- group: design
  href: https://artifacts.apis.io/engram-page/conventions/engram-page-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/engram-page-conventions.yml
- group: design
  href: https://artifacts.apis.io/engram-page/conventions/engram-page-conventions.yml
  title: ''
  type: Conventions
  url: conventions/engram-page-conventions.yml
- group: auth
  href: https://artifacts.apis.io/engram-page/security/engram-page-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/engram-page-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/engram-page/authentication/engram-page-authentication.yml
  title: ''
  type: Authentication
  url: authentication/engram-page-authentication.yml
- group: design
  href: https://artifacts.apis.io/engram-page/errors/engram-page-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/engram-page-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/engram-page/llms/engram-page-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/engram-page-llms.txt
- group: auth
  href: https://artifacts.apis.io/engram-page/well-known/engram-page-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/engram-page-security.txt
- group: agent
  href: https://artifacts.apis.io/engram-page/well-known/engram-page-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/engram-page-well-known.yml
- group: other
  href: https://artifacts.apis.io/engram-page/hosts/engram-page-hosts.yml
  title: ''
  type: Hosts
  url: hosts/engram-page-hosts.yml
- group: other
  href: https://artifacts.apis.io/engram-page/vendors/engram-page-vendors.yml
  title: ''
  type: Vendors
  url: vendors/engram-page-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://engram.page/terms
- group: operate
  title: ''
  type: Support
  url: https://engram.page/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://engram.page/privacy
- group: auth
  href: https://artifacts.apis.io/engram-page/security/engram-page-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/engram-page-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/engram-page/security/engram-page-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/engram-page-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://engram.page/
- group: docs
  title: ''
  type: Documentation
  url: https://engram.page/docs
- group: docs
  title: ''
  type: APIReference
  url: https://engram.page/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://engram.page/docs/self-host/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://engram.page/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://engram.page/docs/changelog
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.engram.page/openapi
  - status: 401
    url: https://api.engram.page/mcp
  - status: 200
    url: https://engram.page/
  reason: partner-login
  state: gated
created: '2026-11-06'
description: Engram provides a personal AI memory vault, allowing users to store notes that AI models can access across devices. The service offers frontier‑grade search over markdown notes, integrates with Claude, Cursor, ChatGPT, and any MCP client, and supports quick switching between AI providers while keeping data private.
image: https://engram.page/favicon.svg
jsonld:
- class_count: 90
  name: Engram Page Context
  property_count: 182
  slug: engram-page-context
layout: provider
modified: '2026-11-06'
name: Engram
nav: Providers
network: true
overview: 'Engram publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Personal Data, Note Taking, Knowledge Base, and Privacy.


  The Engram catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Engram''s developer surface includes authentication, support, documentation, API reference, getting-started guide, pricing, changelog, and 21 more developer resources.'
plans:
- name: Engram Plans Pricing
  plan_count: 3
  slug: engram-page-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Engram API Rules
  rule_count: 65
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 15
  slug: engram-page-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 38.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.55
  coverage:
    artifact_dirs: 19
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 17.5
    developer_ergonomics: 50.5
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.5
  provenance:
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: Engram Authentication
  slug: engram-page-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Engram Domain Security
  slug: engram-page-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Engram Vulnerability Disclosure
  slug: engram-page-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: notes
  slug: engram-page-notes
  url: https://artifacts.apis.io/engram-page/skills/engram-page-notes.md
slug: engram-page
tags:
- Artificial Intelligence
- Personal Data
- Note Taking
- Knowledge Base
- Privacy
website: https://engram.page/
---
