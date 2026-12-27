---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Public API providing observed player data and game-file information for WoW: Forever.'
  name: Everloot API
  slug: everloot-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/everloot-app/rules/everloot-app-rules.yml
  title: ''
  type: Spectral
  url: rules/everloot-app-rules.yml
- group: operate
  href: https://artifacts.apis.io/everloot-app/rate-limits/everloot-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/everloot-app-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/everloot-app/vocabulary/everloot-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/everloot-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/everloot-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/everloot-app/conventions/everloot-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/everloot-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/everloot-app/authentication/everloot-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/everloot-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/everloot-app/errors/everloot-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/everloot-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/everloot-app/conformance/everloot-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/everloot-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/everloot-app/llms/everloot-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everloot-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/everloot-app/well-known/everloot-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/everloot-app-security.txt
- group: agent
  href: https://artifacts.apis.io/everloot-app/well-known/everloot-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/everloot-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/everloot-app/hosts/everloot-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everloot-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/everloot-app/vendors/everloot-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/everloot-app-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://everloot.app/security
- group: company
  title: ''
  type: Newsroom
  url: https://everloot.app/news
- group: start
  title: ''
  type: GettingStarted
  url: https://everloot.app/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/everloot-app/security/everloot-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/everloot-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/everloot-app/security/everloot-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everloot-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everloot.app/
- group: docs
  title: ''
  type: Documentation
  url: https://everloot.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://everloot.app/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://everloot.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://everloot.app/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Everloot
- group: commercial
  href: https://artifacts.apis.io/everloot-app/terms/everloot-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/everloot-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/everloot-app/privacy/everloot-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/everloot-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/everloot-app/eligibility/everloot-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/everloot-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/everloot-app/ai-preferences/everloot-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/everloot-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/everloot-app/data-license/everloot-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/everloot-app-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://everloot.app/mcp
  - status: 200
    url: https://everloot.app/
  reason: partner-login
  state: gated
created: '2026-11-07'
description: 'Everloot provides a public, community‑driven database and suite of tools for the WoW: Forever game. It tracks loot windows, guild information, auction house prices, and offers talent calculators, raid builders, and farming routes. The platform aggregates data from player‑submitted addons, presenting it via an open API and MCP server under CC BY‑SA 4.0. Launched on November 4 2026, Everloot aims to give players transparent, verifiable game data.'
image: https://everloot.app/opengraph-image?b19809b4be1ca76e
layout: provider
modified: '2026-11-07'
name: Everloot
nav: Providers
network: true
overview: 'Everloot publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, WoW, Database, Guild Tracker, and Tools.


  The Everloot catalog on APIs.io includes 1 Spectral governance ruleset.


  Everloot''s developer surface includes authentication, getting-started guide, documentation, API reference, and 25 more developer resources.'
random_paper: 6
rate_limits:
- limit_count: 2
  name: Everloot Rate Limits
  slug: everloot-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Everloot API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: everloot-app-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 31.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.61
  coverage:
    artifact_dirs: 28
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 45.8
    discoverability: 85.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.6
  provenance:
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Everloot Authentication
  slug: everloot-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Everloot Domain Security
  slug: everloot-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Everloot Vulnerability Disclosure
  slug: everloot-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: corpus
  slug: everloot-app-corpus
  url: https://artifacts.apis.io/everloot-app/skills/everloot-app-corpus.md
slug: everloot-app
tags:
- Gaming
- WoW
- Database
- Guild Tracker
- Tools
website: https://everloot.app/
---
