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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for EximAgent platform providing trade intelligence and HS code lookup.
  name: EximAgent API
  slug: eximagent-api
- description: 'EximAgent API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: EximAgent API
  slug: eximagent-ai-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/eximagent-ai/plans/eximagent-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eximagent-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/eximagent-ai/rules/eximagent-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/eximagent-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/eximagent-ai/vocabulary/eximagent-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eximagent-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/eximagent-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/eximagent-ai/cli/eximagent-ai-cli.yml
  title: ''
  type: CLI
  url: cli/eximagent-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/eximagent-ai/security/eximagent-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/eximagent-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eximagent-ai/authentication/eximagent-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eximagent-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/eximagent-ai/errors/eximagent-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eximagent-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eximagent-ai/conformance/eximagent-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eximagent-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eximagent-ai/llms/eximagent-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eximagent-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/eximagent-ai/well-known/eximagent-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eximagent-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/eximagent-ai/well-known/eximagent-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eximagent-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/eximagent-ai/hosts/eximagent-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eximagent-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/eximagent-ai/vendors/eximagent-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eximagent-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eximagent.ai/policies/terms
- group: operate
  title: ''
  type: Support
  url: https://support.eximagent.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eximagent.ai/policies/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://eximagent.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://eximagent.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://eximagent.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://eximagent.ai/docs/reference/errors
- group: start
  title: ''
  type: GettingStarted
  url: https://eximagent.ai/docs/agents
- group: auth
  href: https://artifacts.apis.io/eximagent-ai/security/eximagent-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eximagent-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eximagent-ai/security/eximagent-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eximagent-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eximagent.ai/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://eximagent.ai/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-07'
  detail: Documentation is available as markdown but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found.
  evidence:
  - status: 200
    url: https://eximagent.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: EximAgent is an AI‑powered platform that helps global traders find export buyers, research companies, and explore HS codes and tariffs. The service offers conversational assistance to streamline international trade intelligence and market entry.
image: https://eximagent.ai/social-preview.png
layout: provider
modified: '2026-11-07'
name: EximAgent
nav: Providers
network: true
overview: 'EximAgent is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Trade, Export, Market Research, and Software-as-a-Service.


  The EximAgent catalog on APIs.io includes 1 Spectral governance ruleset.


  EximAgent''s developer surface includes CLI, authentication, support, pricing, documentation, engineering blog, API reference, and 19 more developer resources.'
plans:
- name: EximAgent Plans Pricing
  plan_count: 4
  slug: eximagent-ai-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: EximAgent API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: eximagent-ai-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 37.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.22
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 62.1
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EximAgent Authentication
  slug: eximagent-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: EximAgent Domain Security
  slug: eximagent-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EximAgent Vulnerability Disclosure
  slug: eximagent-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: eximagent-ai
tags:
- Artificial Intelligence
- Trade
- Export
- Market Research
- Software-as-a-Service
website: https://eximagent.ai/
---
