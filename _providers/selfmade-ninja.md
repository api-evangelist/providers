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
    agent_card: false
    agent_skills: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Selfmade Ninja Labs platform, providing lab management and AI integration.
  name: Selfmade Ninja Labs API
  slug: selfmade-ninja-labs-api
- description: 'Selfmade Ninja API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Selfmade Ninja API
  slug: selfmade-ninja-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/selfmade-ninja/rules/selfmade-ninja-rules.yml
  title: ''
  type: Spectral
  url: rules/selfmade-ninja-rules.yml
- group: design
  href: https://artifacts.apis.io/selfmade-ninja/vocabulary/selfmade-ninja-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/selfmade-ninja-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/selfmade-ninja/conformance/selfmade-ninja-conformance.yml
  title: ''
  type: Conformance
  url: conformance/selfmade-ninja-conformance.yml
- group: auth
  href: https://artifacts.apis.io/selfmade-ninja/well-known/selfmade-ninja-portal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/selfmade-ninja-portal-security.txt
- group: agent
  href: https://artifacts.apis.io/selfmade-ninja/well-known/selfmade-ninja-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/selfmade-ninja-well-known.yml
- group: other
  href: https://artifacts.apis.io/selfmade-ninja/hosts/selfmade-ninja-hosts.yml
  title: ''
  type: Hosts
  url: hosts/selfmade-ninja-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://selfmade.ninja/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/selfmadeninja
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.selfmade.ninja/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.selfmade.ninja/getting-started
- group: auth
  href: https://artifacts.apis.io/selfmade-ninja/security/selfmade-ninja-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/selfmade-ninja-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://selfmade.ninja/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.selfmade.ninja
- group: company
  title: ''
  type: Blog
  url: https://blog.selfmade.ninja
- group: commercial
  title: ''
  type: TermsOfService
  url: https://selfmade.ninja/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://selfmade.ninja/policy
- group: operate
  title: ''
  type: Support
  url: https://selfmade.ninja/contact
coverage:
  checked: '2026-11-24'
  detail: Docs site renders content via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.selfmade.ninja/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: Selfmade Ninja provides an online academy that offers industry‑ready courses and hands‑on gamified labs in areas such as cybersecurity, AI agents, full‑stack web engineering, Internet of Things, and product engineering. The platform targets learners seeking practical deep‑tech skills and offers trial access, sponsorships, and certification verification.
layout: provider
modified: '2026-11-24'
name: Selfmade Ninja
nav: Providers
network: true
overview: 'Selfmade Ninja is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cybersecurity, Artificial Intelligence, IoT, Full‑Stack Web Engineering, and Product Engineering.


  The Selfmade Ninja catalog on APIs.io includes 1 Spectral governance ruleset.


  Selfmade Ninja''s developer surface includes getting-started guide, documentation, engineering blog, support, and 13 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Selfmade Ninja API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: selfmade-ninja-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 26.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.02
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Selfmade Ninja Domain Security
  slug: selfmade-ninja-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: selfmade-ninja
tags:
- Cybersecurity
- Artificial Intelligence
- IoT
- Full‑Stack Web Engineering
- Product Engineering
- Hands‑on Labs
- Online Courses
website: https://selfmade.ninja/
---
