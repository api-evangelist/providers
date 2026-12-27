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
- description: Navier AI's Prism platform API documentation
  name: Prism API
  slug: prism-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/navier-ai/plans/navier-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/navier-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/navier-ai/changelog/navier-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/navier-ai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/navier-ai/llms/navier-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/navier-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/navier-ai/hosts/navier-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/navier-ai-hosts.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.navier.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.navier.ai/prism/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.navier.ai/prism/setup
- group: auth
  href: https://artifacts.apis.io/navier-ai/security/navier-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/navier-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://navier.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.navier.ai/prism
- group: commercial
  title: ''
  type: Pricing
  url: https://navier.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://navier.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://navier.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://navier.ai/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://navierai.instatus.com/
coverage:
  checked: '2026-12-23'
  detail: Docs page https://docs.navier.ai/prism returns HTML without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.navier.ai/prism
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Navier AI builds Prism, an AI‑powered platform that unifies CAD, simulation, and code generation for hardware engineering. Engineers can design, run solvers, and generate reports all within a single environment driven by intelligent agents. Founded in 2024 and backed by Y‑Combinator, Navier AI aims to accelerate product development cycles and reduce manual effort across the hardware design workflow.
image: https://www.navier.ai/SocialPreview.png
layout: provider
modified: '2026-12-23'
name: Navier AI
nav: Providers
network: true
overview: 'Navier AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Hardware, Engineering, Platform, and CAD.


  Navier AI''s developer surface includes changelog, getting-started guide, documentation, pricing, support, and 10 more developer resources.'
plans:
- name: Navier AI Plans Pricing
  plan_count: 1
  slug: navier-ai-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 25.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.88
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 28.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Navier AI Domain Security
  slug: navier-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: navier-ai
tags:
- Artificial Intelligence
- Hardware
- Engineering
- Platform
- CAD
website: https://navier.ai
---
