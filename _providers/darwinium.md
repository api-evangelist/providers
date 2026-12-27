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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/darwinium/changelog/darwinium-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/darwinium-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.darwinium.com/
- group: auth
  href: https://artifacts.apis.io/darwinium/authentication/darwinium-authentication.yml
  title: ''
  type: Authentication
  url: authentication/darwinium-authentication.yml
- group: agent
  href: https://artifacts.apis.io/darwinium/llms/darwinium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/darwinium-llms.txt
- group: other
  href: https://artifacts.apis.io/darwinium/hosts/darwinium-hosts.yml
  title: ''
  type: Hosts
  url: hosts/darwinium-hosts.yml
- group: other
  href: https://artifacts.apis.io/darwinium/vendors/darwinium-vendors.yml
  title: ''
  type: Vendors
  url: vendors/darwinium-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.darwinium.com/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://www.darwinium.com/status
- group: company
  title: ''
  type: Newsroom
  url: https://www.darwinium.com/resources/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.darwinium.com
- group: company
  title: ''
  type: Blog
  url: https://www.darwinium.com/resources/tag/blog
- group: auth
  href: https://artifacts.apis.io/darwinium/security/darwinium-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/darwinium-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/darwinium/security/darwinium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/darwinium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.darwinium.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.darwinium.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.darwinium.com/docs/event-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.darwinium.com/docs/overview
- group: operate
  title: ''
  type: Support
  url: https://www.darwinium.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.darwinium.com/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 403
    url: https://portal.darwinium.com/graphql
  - status: 401
    url: https://trust.darwinium.com/graphql
  - status: 200
    url: https://www.darwinium.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: partner-login
  state: gated
created: '2026-11-30'
description: Darwinium provides digital security and fraud prevention solutions for eCommerce, marketplaces, gaming, fintech, retail banking, and airlines. Their platform uses agent intent detection, behavioral identification, and edge deployment to protect customer journeys in real time, offering tools for account security, fraud detection, and abuse prevention.
image: https://cdn.ploy.ai/79e2c920-8622-4c6b-b6b9-175a5b025cbc/user/93b53e44-a6500053437d11dd0df4bb66669ba63df7d79749-2400x1260.webp
layout: provider
modified: '2026-11-30'
name: Darwinium
nav: Providers
network: true
overview: 'Darwinium is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Fraud Prevention, Digital Identity, and API Platform.


  Darwinium''s developer surface includes changelog, authentication, engineering blog, documentation, API reference, getting-started guide, support, and 12 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 25.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.12
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 57.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: Darwinium Authentication
  slug: darwinium-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Darwinium Domain Security
  slug: darwinium-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Darwinium Trust Center
  slug: darwinium-trust-center
  summary_line: SOC 2, ISO 27001
slug: darwinium
tags:
- Company
- Security
- Fraud Prevention
- Digital Identity
- API Platform
website: https://www.darwinium.com/
---
