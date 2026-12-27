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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://tinder.com/security/intl/en/
- group: agent
  href: https://artifacts.apis.io/tinder/llms/tinder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tinder-llms.txt
- group: other
  href: https://artifacts.apis.io/tinder/hosts/tinder-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tinder-hosts.yml
- group: other
  href: https://artifacts.apis.io/tinder/vendors/tinder-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tinder-vendors.yml
- group: build
  href: https://artifacts.apis.io/tinder/packages/tinder-packages.yml
  title: ''
  type: SDKs
  url: packages/tinder-packages.yml
- group: build
  href: https://artifacts.apis.io/tinder/packages/tinder-packages.yml
  title: ''
  type: Packages
  url: packages/tinder-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tinder
- group: auth
  href: https://artifacts.apis.io/tinder/security/tinder-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tinder-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tinder/security/tinder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tinder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tinder.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tinder.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tinder.com/terms
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://tinder.com/mcp
  - status: 200
    url: https://tinder.com
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Tinder is the world’s most popular dating app, connecting millions of people worldwide to meet new friends, dates, or relationships. With over 55 billion matches to date, the platform offers swipe‑based matching, profile customization, and safety features like photo verification and reporting tools. Users can chat, share photos, and explore events, while the service supports iOS, Android, and web clients, and integrates with social login options. Tinder emphasizes user privacy, providing clear policies and controls over data usage.
image: https://tinder.com/static/tinder-o2.png
layout: provider
modified: '2026-12-17'
name: Tinder
nav: Providers
network: true
overview: Tinder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Dating, Social, Mobile, Matchmaking, and Community.
random_paper: 6
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.73
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tinder Domain Security
  slug: tinder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tinder Trust Center
  slug: tinder-trust-center
  summary_line: ISO 27001, ISO 27017, PCI DSS
slug: tinder
tags:
- Dating
- Social
- Mobile
- Matchmaking
- Community
website: https://tinder.com
---
