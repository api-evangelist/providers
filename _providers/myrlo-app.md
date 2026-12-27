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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Myrlo Agentic Access
  operation_count: 11
  slug: myrlo-app-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- description: Public discovery and health endpoints for Myrlo platform.
  name: Myrlo API
  slug: myrlo-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/myrlo-app/agentic-access/myrlo-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/myrlo-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/myrlo-app/rules/myrlo-app-rules.yml
  title: ''
  type: Spectral
  url: rules/myrlo-app-rules.yml
- group: operate
  href: https://artifacts.apis.io/myrlo-app/changelog/myrlo-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/myrlo-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/myrlo-app/conformance/myrlo-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/myrlo-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/myrlo-app/llms/myrlo-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myrlo-app-llms.txt
- group: other
  href: https://artifacts.apis.io/myrlo-app/a2a/myrlo-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/myrlo-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/myrlo-app/well-known/myrlo-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myrlo-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/myrlo-app/hosts/myrlo-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myrlo-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/myrlo-app/vendors/myrlo-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myrlo-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myrlo.app/terms
- group: operate
  title: ''
  type: Support
  url: https://myrlo.app/help
- group: operate
  title: ''
  type: Roadmap
  url: https://myrlo.app/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myrlo.app/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://myrlo.app/guides/ai-authoring
- group: operate
  title: ''
  type: ChangeLog
  url: https://myrlo.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://myrlo.app/blog
- group: auth
  href: https://artifacts.apis.io/myrlo-app/security/myrlo-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myrlo-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myrlo.app/
created: '2026-11-18'
description: Myrlo connects stories, characters, and places inside fictional worlds built for many roleplay experiences. It offers a platform where users can choose a world, enter a scenario, cast characters, and roleplay naturally through text, fostering collaborative storytelling across diverse fictional settings.
image: https://myrlo.app/images/hero/simulate.webp
layout: provider
modified: '2026-11-18'
name: Myrlo
nav: Providers
network: true
overview: 'Myrlo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Interactive Fiction, Roleplay, and Storytelling.


  The Myrlo catalog on APIs.io includes 1 Spectral governance ruleset.


  Myrlo''s developer surface includes changelog, support, documentation, engineering blog, and 14 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Myrlo API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: myrlo-app-rules
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    base: 19.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.51
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 83.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Myrlo Domain Security
  slug: myrlo-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: myrlo-app
tags:
- Company
- Artificial Intelligence
- Interactive Fiction
- Roleplay
- Storytelling
website: https://myrlo.app/
---
