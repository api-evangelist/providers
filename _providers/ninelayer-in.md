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
    agent_skills: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mcp.ninelayer.in
  baseurl_source: declared
  description: 'Ninelayer API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Ninelayer API
  slug: ninelayer-in-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/ninelayer-in/plans/ninelayer-in-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ninelayer-in-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ninelayer-in/rules/ninelayer-in-rules.yml
  title: ''
  type: Spectral
  url: rules/ninelayer-in-rules.yml
- group: design
  href: https://artifacts.apis.io/ninelayer-in/vocabulary/ninelayer-in-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ninelayer-in-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ninelayer-in/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/ninelayer-in/changelog/ninelayer-in-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ninelayer-in-changelog.yml
- group: design
  href: https://artifacts.apis.io/ninelayer-in/conformance/ninelayer-in-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ninelayer-in-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ninelayer-in/llms/ninelayer-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ninelayer-in-llms.txt
- group: other
  href: https://artifacts.apis.io/ninelayer-in/hosts/ninelayer-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ninelayer-in-hosts.yml
- group: other
  href: https://artifacts.apis.io/ninelayer-in/vendors/ninelayer-in-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ninelayer-in-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://ninelayer.in/playground
- group: operate
  title: ''
  type: ChangeLog
  url: https://ninelayer.in/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://ninelayer.in/quickstart
- group: auth
  href: https://artifacts.apis.io/ninelayer-in/security/ninelayer-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ninelayer-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ninelayer.in/
- group: company
  title: ''
  type: Blog
  url: https://ninelayer.in/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ninelayer.in/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ninelayer.in/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ninelayer.in/terms
created: '2026-11-19'
description: Ninelayer provides a search layer for AI agents, combining public web results, proprietary data, and memory of the agent. It offers fast, scoped, and cited context packets, enabling agents to retrieve and cite information from the open web, user‑uploaded corpora, and the agent’s own memory. The platform emphasizes privacy, security, and real‑time freshness, with features like encrypted storage, per‑project isolation, and transparent provenance for each fact returned.
image: https://ninelayer.in/opengraph-image?522d94880e98bb1c
layout: provider
modified: '2026-11-19'
name: Ninelayer
nav: Providers
network: true
overview: 'Ninelayer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Search, Context, Privacy, and Security.


  The Ninelayer catalog on APIs.io includes 1 Spectral governance ruleset.


  Ninelayer''s developer surface includes changelog, sandbox, getting-started guide, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Ninelayer Plans Pricing
  plan_count: 10
  slug: ninelayer-in-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Ninelayer API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: ninelayer-in-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 30.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.41
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 27.2
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ninelayer Domain Security
  slug: ninelayer-in-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ninelayer-in
tags:
- Artificial Intelligence
- Search
- Context
- Privacy
- Security
website: https://ninelayer.in/
---
