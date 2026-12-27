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
    agentic_access: derived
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
    markdown_negotiation: true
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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Connectively Agentic Access
  operation_count: 2
  slug: connectively-us-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Read-only API for Connectively Help Center posts.
  name: Help Center Content API
  slug: help-center-content-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/connectively-us/agentic-access/connectively-us-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/connectively-us-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/connectively-us/plans/connectively-us-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/connectively-us-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/connectively-us/rules/connectively-us-rules.yml
  title: ''
  type: Spectral
  url: rules/connectively-us-rules.yml
- group: agent
  href: https://artifacts.apis.io/connectively-us/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/connectively-us/changelog/connectively-us-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/connectively-us-changelog.yml
- group: design
  href: https://artifacts.apis.io/connectively-us/conformance/connectively-us-conformance.yml
  title: ''
  type: Conformance
  url: conformance/connectively-us-conformance.yml
- group: agent
  href: https://artifacts.apis.io/connectively-us/llms/connectively-us-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/connectively-us-llms.txt
- group: agent
  href: https://artifacts.apis.io/connectively-us/well-known/connectively-us-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/connectively-us-well-known.yml
- group: other
  href: https://artifacts.apis.io/connectively-us/hosts/connectively-us-hosts.yml
  title: ''
  type: Hosts
  url: hosts/connectively-us-hosts.yml
- group: other
  href: https://artifacts.apis.io/connectively-us/vendors/connectively-us-vendors.yml
  title: ''
  type: Vendors
  url: vendors/connectively-us-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.connectively.us/terms
- group: operate
  title: ''
  type: Support
  url: https://www.connectively.us/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.connectively.us/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.connectively.us/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.connectively.us/media
- group: other
  title: ''
  type: Leadership
  url: https://www.connectively.us/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.connectively.us/changelog
- group: company
  title: ''
  type: Blog
  url: https://blog.connectively.us
- group: auth
  href: https://artifacts.apis.io/connectively-us/security/connectively-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/connectively-us-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.connectively.us
- group: docs
  title: ''
  type: Documentation
  url: https://www.connectively.us/api-integration
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://blog.connectively.us/openapi.json
  - status: null
    url: https://docs.connectively.us/openapi.json
  - status: 401
    url: https://www.connectively.us/api/mcp
  - status: 200
    url: https://www.connectively.us
  reason: partner-login
  state: gated
created: '2026-12-07'
description: Connectively provides a platform that connects subject matter experts with publishers, enabling experts to share their knowledge through journalist queries and HARO-style requests. The service offers a free API for accessing live journalist requests, which can be integrated into newsletters, Slack channels, or member portals, and a paid Business API for broader use. It aims to democratize expertise and improve content quality for publishers.
image: https://www.connectively.us/og/connectively.png
layout: provider
modified: '2026-12-07'
name: Connectively
nav: Providers
network: true
overview: 'Connectively is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Journalism, Experts, Content, and Platform.


  The Connectively catalog on APIs.io includes 1 Spectral governance ruleset.


  Connectively''s developer surface includes changelog, support, pricing, engineering blog, documentation, and 16 more developer resources.'
plans:
- name: Connectively Plans Pricing
  plan_count: 7
  slug: connectively-us-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Connectively API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: connectively-us-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 27.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.4
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 87.5
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Connectively Domain Security
  slug: connectively-us-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: list-posts
  slug: connectively-us-list-posts
  url: https://artifacts.apis.io/connectively-us/skills/connectively-us-list-posts.md
slug: connectively-us
tags:
- Company
- Journalism
- Experts
- Content
- Platform
website: https://www.connectively.us
---
