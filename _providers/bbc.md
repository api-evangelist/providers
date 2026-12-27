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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/bbc/well-known/bbc-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bbc-www-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.bbc.com/backstage/security-disclosure-policy/
- group: auth
  href: https://artifacts.apis.io/bbc/well-known/bbc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bbc-security.txt
- group: auth
  href: https://artifacts.apis.io/bbc/well-known/bbc-bbc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bbc-bbc-security.txt
- group: agent
  href: https://artifacts.apis.io/bbc/well-known/bbc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bbc-well-known.yml
- group: other
  href: https://artifacts.apis.io/bbc/hosts/bbc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bbc-hosts.yml
- group: other
  href: https://artifacts.apis.io/bbc/vendors/bbc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bbc-vendors.yml
- group: build
  href: https://artifacts.apis.io/bbc/packages/bbc-packages.yml
  title: ''
  type: SDKs
  url: packages/bbc-packages.yml
- group: build
  href: https://artifacts.apis.io/bbc/packages/bbc-packages.yml
  title: ''
  type: Packages
  url: packages/bbc-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.bbc.co.uk/
- group: company
  title: ''
  type: Newsroom
  url: https://www.bbc.co.uk/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bbc
- group: auth
  href: https://artifacts.apis.io/bbc/security/bbc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bbc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bbc/security/bbc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bbc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bbc.co.uk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.bbc.com/login-required
- group: docs
  title: ''
  type: Documentation
  url: https://www.bbc.co.uk/help
- group: company
  title: ''
  type: Blog
  url: https://www.bbc.co.uk/blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bbc.co.uk/usingthebbc/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bbc.co.uk/usingthebbc/privacy
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/bbc/tams/blob/05c2938a2a443cdd550a42cf8c4a432db10af942/api/.spectral.yaml
coverage:
  checked: 2026-09-22
  detail: Developer portal requires login, blocking access to API documentation.
  evidence:
  - status: 200
    url: https://developer.bbc.com/login-required
  reason: partner-login
  state: gated
created: '2026-09-22'
description: The British Broadcasting Corporation (BBC) is the United Kingdom’s public service broadcaster, providing news, television, radio, and online content worldwide. It operates a vast digital platform, offers a range of APIs for developers, and maintains extensive documentation for its services, including news feeds, media assets, and data services. The BBC is a trusted source of information and cultural programming, serving millions of users across the globe.
image: https://static.files.bbci.co.uk/core/website/assets/static/bbc/images/metadata/poster-1024x576.efe9db7f43.png
layout: provider
modified: '2026-09-22'
name: BBC
nav: Providers
network: true
overview: 'BBC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Broadcasting, News, and Public Service.


  The BBC catalog on APIs.io includes 1 Spectral governance ruleset.


  BBC''s developer surface includes support, documentation, engineering blog, and 18 more developer resources.'
random_paper: 15
rules:
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: BBC — tams rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 0
  slug: bbc-tams-spectral-rules
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 17.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.0
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 5.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 15.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 60.7
    operational_transparency: 14.3
  previous_composite: 19.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bbc/bbc-2026-10-11T101635.png
security:
- kind: domain-security
  name: BBC Domain Security
  slug: bbc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BBC Vulnerability Disclosure
  slug: bbc-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bbc
tags:
- Company
- Media
- Broadcasting
- News
- Public Service
website: https://bbc.co.uk/
---
