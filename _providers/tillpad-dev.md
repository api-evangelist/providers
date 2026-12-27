---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Bounded storage and search for agent jobs with key/value store, email inboxes, and scheduled tasks.
  name: Tillpad API
  slug: tillpad-api
- baseURL: https://tillpad.dev
  baseurl_source: declared
  description: Bounded storage and search for agent jobs. Metered KVP, memory conventions (prefs/facts/run), RAG, receive-only email inboxes, scheduled HTTPS jobs, run keys with wipe receipts. Authenticate with Bear
  name: Tillpad Api API
  slug: tillpad-api-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/tillpad-dev/rules/tillpad-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/tillpad-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/tillpad-dev/conformance/tillpad-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tillpad-dev-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/tillpad-dev/plans/tillpad-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tillpad-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tillpad-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tillpad-dev/errors/tillpad-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tillpad-dev-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/tillpad-dev/llms/tillpad-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tillpad-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/tillpad-dev/a2a/tillpad-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tillpad-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tillpad-dev/well-known/tillpad-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tillpad-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/tillpad-dev/hosts/tillpad-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tillpad-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/tillpad-dev/vendors/tillpad-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tillpad-dev-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://tillpad.dev/login
- group: start
  title: ''
  type: GettingStarted
  url: https://tillpad.dev/scratchpad.txt
- group: docs
  title: ''
  type: APIReference
  url: https://tillpad.dev/swagger
- group: auth
  href: https://artifacts.apis.io/tillpad-dev/security/tillpad-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tillpad-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tillpad.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://tillpad.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://tillpad.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tillpad.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tillpad.dev/privacy
created: '2026-11-26'
description: Tillpad provides AI agent tools with a spending cap, offering files, notes, search, email, and scheduled tasks for AI agents. Users can pay only for what each agent uses, ensuring cost control while leveraging AI capabilities across various use cases such as spending caps, agent inboxes, and specialized bots.
image: https://tillpad.dev/og-card.png
layout: provider
modified: '2026-11-26'
name: Tillpad
nav: Providers
network: true
overview: 'Tillpad publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Api API, and 1 more. Tagged areas include Artificial Intelligence, Agents, Tools, Productivity, and Cost-Control.


  The Tillpad catalog on APIs.io includes 1 Spectral governance ruleset.


  Tillpad''s developer surface includes getting-started guide, API reference, documentation, pricing, and 15 more developer resources.'
plans:
- name: Tillpad Plans Pricing
  plan_count: 3
  slug: tillpad-dev-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Tillpad API Rules
  rule_count: 31
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 3
  slug: tillpad-dev-rules
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.88
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 36.7
    developer_ergonomics: 34.2
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.9
  provenance:
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Tillpad Domain Security
  slug: tillpad-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tillpad-dev
tags:
- Artificial Intelligence
- Agents
- Tools
- Productivity
- Cost-Control
- Company
website: https://tillpad.dev/
---
