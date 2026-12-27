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
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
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
  score: 15.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/hearsaysocial/rate-limits/hearsaysocial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hearsaysocial-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/hearsaysocial/cli/hearsaysocial-cli.yml
  title: ''
  type: CLI
  url: cli/hearsaysocial-cli.yml
- group: operate
  href: https://artifacts.apis.io/hearsaysocial/changelog/hearsaysocial-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hearsaysocial-changelog.yml
- group: auth
  href: https://artifacts.apis.io/hearsaysocial/authentication/hearsaysocial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hearsaysocial-authentication.yml
- group: agent
  href: https://artifacts.apis.io/hearsaysocial/llms/hearsaysocial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hearsaysocial-llms.txt
- group: agent
  href: https://artifacts.apis.io/hearsaysocial/well-known/hearsaysocial-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hearsaysocial-well-known.yml
- group: other
  href: https://artifacts.apis.io/hearsaysocial/hosts/hearsaysocial-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hearsaysocial-hosts.yml
- group: other
  href: https://artifacts.apis.io/hearsaysocial/vendors/hearsaysocial-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hearsaysocial-vendors.yml
- group: build
  href: https://artifacts.apis.io/hearsaysocial/packages/hearsaysocial-packages.yml
  title: ''
  type: SDKs
  url: packages/hearsaysocial-packages.yml
- group: build
  href: https://artifacts.apis.io/hearsaysocial/packages/hearsaysocial-packages.yml
  title: ''
  type: Packages
  url: packages/hearsaysocial-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.yext.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.yext.com/hc/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yext.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.yext.com/about/newsroom
- group: start
  title: ''
  type: Login
  url: https://www.yext.com/users/login
- group: other
  title: ''
  type: Leadership
  url: https://www.yext.com/about/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.yext.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.yext.com/docs/cli/getting-started/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.yext.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yext
- group: auth
  href: https://artifacts.apis.io/hearsaysocial/security/hearsaysocial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hearsaysocial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.yext.com
coverage:
  checked: '2026-12-03'
  detail: Hearsaysocial is a product under Yext and does not expose its own independent API surface.
  evidence:
  - status: 200
    url: https://hearsaysocial.com
  reason: tenant-only
  state: none
created: '2026-12-03'
description: Yext provides an enterprise agentic marketing platform that helps businesses manage their digital presence, local listings, reviews, and compliant 1:1 messaging through its Hearsay Relate product. The platform enables AI‑driven search visibility, content management, and customer engagement across web, mobile, and social channels, supporting financial services, healthcare, retail, and other industries.
image: https://a.storyblok.com/f/291040917547085/1200x630/a9ff3cc8bf/yext-website-og-image_1200x630.png
layout: provider
modified: '2026-12-03'
name: Yext
nav: Providers
network: true
overview: 'Yext is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Artificial Intelligence, Enterprise, Customer Engagement, and Platform.


  Yext''s developer surface includes CLI, changelog, authentication, support, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 24
rate_limits:
- limit_count: 4
  name: Yext Rate Limits
  slug: hearsaysocial-rate-limits
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 28.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.63
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 58.9
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.6
  provenance: null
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
screenshot: https://apis.io/screenshots/hearsaysocial/hearsaysocial-2026-12-08T214109.png
security:
- kind: authentication
  name: Yext Authentication
  slug: hearsaysocial-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Yext Domain Security
  slug: hearsaysocial-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hearsaysocial
tags:
- Marketing
- Artificial Intelligence
- Enterprise
- Customer Engagement
- Platform
website: https://www.yext.com
---
