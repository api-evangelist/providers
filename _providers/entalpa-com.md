---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Entalpa platform as documented
  name: Entalpa API
  slug: entalpa-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/entalpa-com/plans/entalpa-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/entalpa-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/entalpa-com/conformance/entalpa-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/entalpa-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/entalpa-com/llms/entalpa-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entalpa-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/entalpa-com/well-known/entalpa-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/entalpa-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/entalpa-com/hosts/entalpa-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entalpa-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/entalpa-com/vendors/entalpa-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entalpa-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://entalpa.com/en/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://entalpa.com/en/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://entalpa.com/en/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/entalpa
- group: docs
  title: ''
  type: Documentation
  url: https://entalpa.com/en/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://entalpa.com/en/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/entalpa-com/security/entalpa-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entalpa-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entalpa.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/entalpa/entalpa-mcp
coverage:
  checked: '2026-11-07'
  detail: Docs are rendered via JavaScript, no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://entalpa.com/en/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-06'
description: Entalpa is a spec-driven development platform for AI coding agents. It provides a persistent, MCP-native specification layer that captures stakeholders, needs, user stories, requirements, and design. The platform offers atomic locking and surfaces open questions before the build, supporting developers using Claude Code, Cursor, and Codex. By integrating spec-driven workflows, Entalpa aims to streamline AI-assisted software development and improve collaboration across teams.
layout: provider
modified: '2026-11-06'
name: Entalpa
nav: Providers
network: true
overview: 'Entalpa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Development, Spec-Driven, Platform, and Collaboration.


  Entalpa''s developer surface includes pricing, documentation, getting-started guide, and 12 more developer resources.'
plans:
- name: Entalpa Plans Pricing
  plan_count: 3
  slug: entalpa-com-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 24.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.2
    discoverability: 60.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Entalpa Domain Security
  slug: entalpa-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: entalpa-com
tags:
- Artificial Intelligence
- Development
- Spec-Driven
- Platform
- Collaboration
website: https://entalpa.com/
---
