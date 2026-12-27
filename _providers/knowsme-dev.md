---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: knowsme Agentic Access
  operation_count: 5
  slug: knowsme-dev-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- description: Long-term memory service API allowing storage and retrieval of user notes across machines and AI tools.
  name: KnowsMe API
  slug: api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/knowsme-dev/agentic-access/knowsme-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/knowsme-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/knowsme-dev/plans/knowsme-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/knowsme-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/knowsme-dev/rules/knowsme-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/knowsme-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/knowsme-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/knowsme-dev/errors/knowsme-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/knowsme-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/knowsme-dev/conformance/knowsme-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/knowsme-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/knowsme-dev/llms/knowsme-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knowsme-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/knowsme-dev/well-known/knowsme-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/knowsme-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/knowsme-dev/well-known/knowsme-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/knowsme-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/knowsme-dev/hosts/knowsme-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/knowsme-dev-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://knowsme.dev/security
- group: auth
  href: https://artifacts.apis.io/knowsme-dev/authentication/knowsme-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/knowsme-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/knowsme-dev/security/knowsme-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/knowsme-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/knowsme-dev/security/knowsme-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knowsme-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://knowsme.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://knowsme.dev/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://knowsme.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://knowsme.dev/terms
created: '2026-11-13'
description: KnowsMe provides a portable memory service for AI agents, allowing them to store and retrieve user notes across sessions. It emphasizes privacy, with data never used for training, sold, or shared, and offers both free and paid plans. The platform is built by Godspeed Digital Ventures in Accra, Ghana, and includes features like passphrase protection, project rules, and multi‑device synchronization.
image: https://knowsme.dev/icon-512.png
layout: provider
modified: '2026-11-13'
name: knowsme
nav: Providers
network: true
overview: 'knowsme is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Memory, Privacy, and Ghana.


  The knowsme catalog on APIs.io includes 1 Spectral governance ruleset.


  knowsme''s developer surface includes authentication, API reference, and 16 more developer resources.'
plans:
- name: knowsme Plans Pricing
  plan_count: 2
  slug: knowsme-dev-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: knowsme API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: knowsme-dev-rules
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    base: 20.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.98
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.9
    discoverability: 83.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ghana
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/knowsme-dev/knowsme-dev-2026-12-08T223149.png
security:
- kind: authentication
  name: knowsme Authentication
  slug: knowsme-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: knowsme Domain Security
  slug: knowsme-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: knowsme Vulnerability Disclosure
  slug: knowsme-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: knowsme-dev-manage-memory
  slug: knowsme-dev-manage-memory
  url: https://artifacts.apis.io/knowsme-dev/skills/knowsme-dev-manage-memory.md
slug: knowsme-dev
tags:
- Company
- Artificial Intelligence
- Memory
- Privacy
- Ghana
website: https://knowsme.dev/
---
