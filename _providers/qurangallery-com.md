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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/qurangallery-com/rate-limits/qurangallery-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qurangallery-com-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/qurangallery-com/cli/qurangallery-com-cli.yml
  title: ''
  type: CLI
  url: cli/qurangallery-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/qurangallery-com/changelog/qurangallery-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qurangallery-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/qurangallery-com/authentication/qurangallery-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qurangallery-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/qurangallery-com/llms/qurangallery-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qurangallery-com-llms.txt
- group: other
  href: https://artifacts.apis.io/qurangallery-com/hosts/qurangallery-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qurangallery-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/qurangallery-com/vendors/qurangallery-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qurangallery-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://qurangallery.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://qurangallery.com/docs/mcp/getting-started
- group: auth
  href: https://artifacts.apis.io/qurangallery-com/security/qurangallery-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qurangallery-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qurangallery.com/
- group: docs
  title: ''
  type: Documentation
  url: https://qurangallery.com/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://qurangallery.com/developers
- group: operate
  title: ''
  type: Support
  url: https://qurangallery.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qurangallery.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qurangallery.com/privacy
coverage:
  checked: '2026-11-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider’s docs or API hosts.
  evidence:
  - status: error
    url: https://qurangallery.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Quran Gallery provides a free, ad‑free Islamic library on the web, offering the Quran with translations, tafsir, daily adhkar, duas, prayer times, and audio recitations. It supports multiple languages, AI‑powered chat, and a suite of tools for reading, learning, and practicing the Quran, all accessible without an account.
image: https://qurangallery.com/media/home-chat/home-chat-og.jpg
layout: provider
modified: '2026-11-22'
name: Quran Gallery
nav: Providers
network: true
overview: 'Quran Gallery is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Quran, Islamic Library, Translation, Tafsir, and Adhkar.


  Quran Gallery''s developer surface includes CLI, changelog, authentication, getting-started guide, documentation, support, and 10 more developer resources.'
random_paper: 27
rate_limits:
- limit_count: 1
  name: Quran Gallery Rate Limits
  slug: qurangallery-com-rate-limits
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 18.4
      score: 14.1
      weight: 0.15
    base: 24.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.78
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 55.4
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Quran Gallery Authentication
  slug: qurangallery-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Quran Gallery Domain Security
  slug: qurangallery-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: qurangallery-com
tags:
- Quran
- Islamic Library
- Translation
- Tafsir
- Adhkar
- Prayer Times
- Recitation
website: https://qurangallery.com/
---
