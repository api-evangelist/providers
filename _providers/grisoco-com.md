---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    openapi_examples: verified
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Grisoco AI Agentic Access
  operation_count: 1
  slug: grisoco-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Check an AI agent's on-chain payment before it signs.
  name: Agent Transaction Check
  slug: agent-transaction-check
- baseURL: https://check.grisoco.com
  baseurl_source: declared
  description: The Check API from Grisoco AI — 1 operation(s) for check.
  name: Grisoco AI Check API
  slug: grisoco-com-check-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/grisoco-com/capabilities/grisoco-com-capability-edges.yml
  title: Grisoco AI Business Capability Map
  type: CapabilityMap
  url: capabilities/grisoco-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/grisoco-com/agentic-access/grisoco-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/grisoco-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/grisoco-com/plans/grisoco-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grisoco-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/grisoco-com/rules/grisoco-com-rules.yml
  title: ''
  type: Spectral
  url: rules/grisoco-com-rules.yml
- group: design
  href: https://artifacts.apis.io/grisoco-com/json-ld/grisoco-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/grisoco-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/grisoco-com/vocabulary/grisoco-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/grisoco-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/grisoco-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/grisoco-com/data-model/grisoco-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/grisoco-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/grisoco-com/errors/grisoco-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/grisoco-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/grisoco-com/conformance/grisoco-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grisoco-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/grisoco-com/llms/grisoco-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grisoco-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/grisoco-com/well-known/grisoco-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grisoco-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/grisoco-com/hosts/grisoco-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grisoco-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/grisoco-com/authentication/grisoco-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grisoco-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/grisoco-com/security/grisoco-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grisoco-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grisoco.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://grisoco.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://grisoco.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://grisoco.com/transaction-check
- group: commercial
  title: ''
  type: Pricing
  url: https://grisoco.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grisoco.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grisoco.com/privacy
created: '2026-11-10'
description: Grisoco AI provides automated smart‑contract audits for EVM‑compatible chains and DAML, plus an Agent Transaction Check that validates AI‑agent crypto payments before signing. Their platform offers deterministic tools, deep AI review, and ensures payments match exact token, amount, and recipient, delivering allow, warn or block decisions.
image: https://grisoco.com/og-image.png
jsonld:
- class_count: 4
  name: Grisoco Com Context
  property_count: 19
  slug: grisoco-com-context
layout: provider
modified: '2026-11-10'
name: Grisoco AI
nav: Providers
network: true
overview: 'Grisoco AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Check API, and 1 more. Tagged areas include Smart-contract, Artificial Intelligence, Security, Audit, and Payments.


  The Grisoco AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Grisoco AI''s developer surface includes authentication, documentation, API reference, pricing, and 18 more developer resources.'
plans:
- name: Grisoco AI Plans Pricing
  plan_count: 2
  slug: grisoco-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Grisoco AI API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: grisoco-com-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 19.5
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.77
  coverage:
    artifact_dirs: 22
    catalog_earned: 58.8
    catalog_earned_first_party: 8.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 66.6
    developer_ergonomics: 39.0
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/grisoco-com/grisoco-com-2026-12-08T213337.png
security:
- kind: authentication
  name: Grisoco AI Authentication
  slug: grisoco-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Grisoco AI Domain Security
  slug: grisoco-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: transaction-check
  slug: grisoco-com-transaction-check
  url: https://artifacts.apis.io/grisoco-com/skills/grisoco-com-transaction-check.md
slug: grisoco-com
tags:
- Smart-contract
- Artificial Intelligence
- Security
- Audit
- Payments
website: https://grisoco.com/
---
