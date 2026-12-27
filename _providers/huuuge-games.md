---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
  score: 22.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Huuuge Games Agentic Access
  operation_count: 31
  slug: huuuge-games-agentic-access
  summary_line: 31 operations · 18 acting
api_count: 0
artifact_total: 6
asyncapis:
- description: ''
  name: Huuuge Games Webhooks
  slug: huuuge-games-webhooks
common:
- group: other
  href: https://artifacts.apis.io/huuuge-games/capabilities/huuuge-games-capability-edges.yml
  title: Huuuge Games Business Capability Map
  type: CapabilityMap
  url: capabilities/huuuge-games-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/huuuge-games/vendors/huuuge-games-vendors.yml
  title: ''
  type: Vendors
  url: vendors/huuuge-games-vendors.yml
- group: agent
  href: https://artifacts.apis.io/huuuge-games/agentic-access/huuuge-games-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/huuuge-games-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/huuuge-games/rules/huuuge-games-rules.yml
  title: ''
  type: Spectral
  url: rules/huuuge-games-rules.yml
- group: agent
  href: https://artifacts.apis.io/huuuge-games/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/huuuge-games/asyncapi/huuuge-games-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/huuuge-games-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/huuuge-games/authentication/huuuge-games-authentication.yml
  title: ''
  type: Authentication
  url: authentication/huuuge-games-authentication.yml
- group: design
  href: https://artifacts.apis.io/huuuge-games/errors/huuuge-games-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/huuuge-games-problem-types.yml
- group: design
  href: https://artifacts.apis.io/huuuge-games/conformance/huuuge-games-conformance.yml
  title: ''
  type: Conformance
  url: conformance/huuuge-games-conformance.yml
- group: other
  href: https://artifacts.apis.io/huuuge-games/hosts/huuuge-games-hosts.yml
  title: ''
  type: Hosts
  url: hosts/huuuge-games-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://huuugegames.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HuuugeGames
- group: auth
  href: https://artifacts.apis.io/huuuge-games/security/huuuge-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/huuuge-games-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://huuugegames.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://huuugegames.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://huuugegames.com/policy
- group: operate
  title: ''
  type: Support
  url: https://huuugegames.com/support
- group: operate
  title: ''
  type: Contact
  url: https://huuugegames.com/contact
- group: company
  title: ''
  type: Careers
  url: https://huuuge.recruitee.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.huuugegames.com
coverage:
  detail: No public developer documentation or machine‑readable API contracts were found for Huuuge Games.
  evidence:
  - status: 404
    url: https://huuugegames.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: Huuuge Games is a global game developer and publisher focused on building the world’s most social, real‑time, free‑to‑play mobile gaming platform. They create a variety of social casino and casual games, enabling players to connect, compete, and enjoy shared experiences on mobile devices. The company emphasizes real‑time interaction, community building, and a portfolio of titles that cater to casual gamers worldwide.
layout: provider
modified: '2026-12-03'
name: Huuuge Games
nav: Providers
network: true
overview: 'Huuuge Games is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Mobile, Social, and Free-to-Play.


  The Huuuge Games catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Huuuge Games'' developer surface includes authentication, support, and 18 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Huuuge Games API Rules
  rule_count: 40
  severity_counts:
    error: 29
    hint: 0
    info: 3
    warn: 8
  slug: huuuge-games-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 25.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.99
  coverage:
    artifact_dirs: 22
    catalog_earned: 29.5
    catalog_earned_first_party: 0.0
    catalog_gap: 85.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 18.0
    discoverability: 46.4
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: derived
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
screenshot: https://apis.io/screenshots/huuuge-games/huuuge-games-2026-12-08T215532.png
security:
- kind: authentication
  name: Huuuge Games Authentication
  slug: huuuge-games-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Huuuge Games Domain Security
  slug: huuuge-games-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: huuuge-games-create-candidate-with-attachment
  slug: huuuge-games-create-candidate-with-attachment
  url: https://artifacts.apis.io/huuuge-games/skills/huuuge-games-create-candidate-with-attachment.md
slug: huuuge-games
tags:
- Company
- Gaming
- Mobile
- Social
- Free-to-Play
website: https://huuugegames.com/
---
