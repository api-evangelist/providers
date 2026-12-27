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
api_count: 1
apis:
- description: Public API documentation (requires authentication)
  name: Orfium API
  slug: orfium-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/orfium/vendors/orfium-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orfium-vendors.yml
- group: auth
  href: https://artifacts.apis.io/orfium/security/orfium-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/orfium-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/orfium/hosts/orfium-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orfium-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orfium.com/terms-of-use/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.orfium.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orfium.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.orfium.com/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://www.orfium.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.orfium.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Orfium
- group: auth
  href: https://artifacts.apis.io/orfium/security/orfium-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/orfium-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orfium/security/orfium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orfium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.orfium.com
coverage:
  detail: Docs page requires login and returns HTML login shell, no machine-readable spec.
  evidence:
  - status: 200
    url: https://docs.orfium.com/openapi.json
  reason: partner-login
  state: gated
created: '2026-12-17'
description: Orfium is a music rights management platform that helps creators, publishers, record labels, and collecting societies monetize and protect their content across digital platforms. The company offers solutions such as UGC services, SyncTracker licensing, and tools for YouTube, TikTok, and other channels, providing data-driven reporting, cue‑sheet management, and automated licensing workflows. Founded to address fragmented music‑rights data, Orfium builds foundational technology for the entertainment industry, serving a global customer base and supporting creators and rights‑holders in maximizing revenue.
image: https://www.orfium.com/owp-content/uploads/2023/02/blue-logo-1.svg
layout: provider
modified: '2026-12-17'
name: Orfium
nav: Providers
network: true
overview: 'Orfium is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Rights, Management, Licensing, and Technology.


  Orfium''s developer surface includes engineering blog, documentation, and 11 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 15.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orfium Domain Security
  slug: orfium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Orfium Vulnerability Disclosure
  slug: orfium-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: orfium
tags:
- Music
- Rights
- Management
- Licensing
- Technology
website: https://www.orfium.com
---
