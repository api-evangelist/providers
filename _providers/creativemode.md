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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: CreativeMode Agentic Access
  operation_count: 9
  slug: creativemode-agentic-access
  summary_line: 9 operations · 8 acting
api_count: 1
apis:
- description: API for CreativeMode platform, enabling programmatic access to mod creation and management.
  name: CreativeMode API
  slug: creativemode-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/creativemode/agentic-access/creativemode-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/creativemode-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/creativemode/rules/creativemode-rules.yml
  title: ''
  type: Spectral
  url: rules/creativemode-rules.yml
- group: operate
  href: https://artifacts.apis.io/creativemode/changelog/creativemode-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/creativemode-changelog.yml
- group: design
  href: https://artifacts.apis.io/creativemode/errors/creativemode-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/creativemode-problem-types.yml
- group: design
  href: https://artifacts.apis.io/creativemode/conformance/creativemode-conformance.yml
  title: ''
  type: Conformance
  url: conformance/creativemode-conformance.yml
- group: other
  href: https://artifacts.apis.io/creativemode/hosts/creativemode-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/creativemode-hosts.yml
- group: other
  href: https://artifacts.apis.io/creativemode/vendors/creativemode-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/creativemode-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://creativemode.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://creativemode.net/privacy
- group: start
  title: ''
  type: Login
  url: https://creativemode.net/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://creativemode.net/changelog
- group: company
  title: ''
  type: Blog
  url: https://creativemode.net/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://creativemode.net/wiki/quick-start-guide
- group: docs
  title: ''
  type: Documentation
  url: https://dev.creativemode.net/
- group: auth
  href: https://artifacts.apis.io/creativemode/security/creativemode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creativemode-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://creativemode.net
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI or other machine‑readable contract could be retrieved; only HTML docs are available.
  evidence:
  - status: 401
    url: https://api.creativemode.net/openapi.json
  - status: 401
    url: https://api.creativemode.net/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: CreativeMode enables users to create Minecraft mods without any coding experience. Through a web-based platform, creators can design items, tools, weapons, and even vehicles using an intuitive visual editor, share their mods, and join a community of modders. The service offers free starter mods, a Discord community, and a marketplace for creators to showcase and distribute their creations, supporting both Java and Bedrock editions of Minecraft.
image: https://creativemode.net/png/highlight.png
layout: provider
modified: '2026-12-14'
name: CreativeMode
nav: Providers
network: true
overview: 'CreativeMode is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Minecraft, Modding, No-Code, and Community.


  The CreativeMode catalog on APIs.io includes 1 Spectral governance ruleset.


  CreativeMode''s developer surface includes changelog, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: CreativeMode API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: creativemode-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.09
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 25.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 38.7
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 4.1
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: CreativeMode Domain Security
  slug: creativemode-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: creativemode
tags:
- Company
- Minecraft
- Modding
- No-Code
- Community
website: https://creativemode.net
---
