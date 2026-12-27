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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/simplenote/llms/simplenote-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simplenote-llms.txt
- group: other
  href: https://artifacts.apis.io/simplenote/hosts/simplenote-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/simplenote-hosts.yml
- group: build
  href: https://artifacts.apis.io/simplenote/packages/simplenote-packages.yml
  title: ''
  type: SDKs
  url: packages/simplenote-packages.yml
- group: build
  href: https://artifacts.apis.io/simplenote/packages/simplenote-packages.yml
  title: ''
  type: Packages
  url: packages/simplenote-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simplenote.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://simplenote.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simplenote.com/2018/08/24/privacy-policy-update/
- group: start
  title: ''
  type: Login
  url: https://app.simplenote.com/login/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://simplenote.com/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/Automattic/simplenote-electron/releases/latest
- group: company
  title: ''
  type: Blog
  url: https://simplenote.com/blog/
- group: auth
  href: https://artifacts.apis.io/simplenote/security/simplenote-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplenote-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simplenote.com
coverage:
  checked: '2026-12-21'
  detail: Developer portal at https://simplenote.com/developers/ provides documentation but no machine‑readable OpenAPI, GraphQL, AsyncAPI, or gRPC spec.
  evidence:
  - status: 200
    url: https://simplenote.com/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Simplenote is a note‑taking application developed by Automattic. It offers a clean, cross‑platform experience for creating, syncing, and sharing plain‑text or Markdown notes. Users can access their notes via web, desktop, and mobile apps, and developers can integrate with Simplenote through its API built on Simperium. The service emphasizes simplicity, speed, and reliable synchronization across devices.
image: https://i0.wp.com/simplenote.com/wp-content/uploads/2020/07/simplenote_hero.png?fit=1200%2C583&ssl=1
layout: provider
modified: '2026-12-21'
name: Simplenote
nav: Providers
network: true
overview: 'Simplenote is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Notes, Sync, Markdown, and Cross-Platform.


  Simplenote''s developer surface includes support, changelog, engineering blog, and 10 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.94
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Simplenote Domain Security
  slug: simplenote-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: simplenote
tags:
- Company
- Notes
- Sync
- Markdown
- Cross-Platform
website: https://simplenote.com
---
