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
  href: https://artifacts.apis.io/biblegateway/well-known/biblegateway-biblegateway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/biblegateway-biblegateway-security.txt
- group: auth
  href: https://artifacts.apis.io/biblegateway/security/biblegateway-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/biblegateway-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/biblegateway/well-known/biblegateway-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/biblegateway-www-security.txt
- group: auth
  href: https://artifacts.apis.io/biblegateway/well-known/biblegateway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/biblegateway-security.txt
- group: auth
  href: https://artifacts.apis.io/biblegateway/well-known/biblegateway-classic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/biblegateway-classic-security.txt
- group: auth
  href: https://artifacts.apis.io/biblegateway/well-known/biblegateway-beta-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/biblegateway-beta-security.txt
- group: agent
  href: https://artifacts.apis.io/biblegateway/well-known/biblegateway-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/biblegateway-well-known.yml
- group: other
  href: https://artifacts.apis.io/biblegateway/hosts/biblegateway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biblegateway-hosts.yml
- group: other
  href: https://artifacts.apis.io/biblegateway/vendors/biblegateway-vendors.yml
  title: ''
  type: Vendors
  url: vendors/biblegateway-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.biblegateway.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.biblegateway.com/legal/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.biblegateway.com/newsroom/
- group: start
  title: ''
  type: Login
  url: https://www.biblegateway.com/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.biblegateway.com/resources/scripture-engagement/main/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.biblegateway.com/blog/2020/04/the-abide-bible-engaging-scripture-engaging-god/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/biblegateway
- group: auth
  href: https://artifacts.apis.io/biblegateway/security/biblegateway-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/biblegateway-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/biblegateway/security/biblegateway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biblegateway-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://biblegateway.com/
coverage:
  checked: '2026-11-16'
  detail: The public website provides only HTML pages without machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.biblegateway.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Bible Gateway provides a searchable online Bible with over 150 versions and 50 languages, offering reading plans, devotionals, and study tools. Users can read, hear, and study Scripture, access mobile apps, and explore a vast library of resources to deepen their faith.
image: https://www.biblegateway.com/assets/images/logos/logo_bg-sharing.png?0e3c02c6
layout: provider
modified: '2026-11-16'
name: Bible Gateway
nav: Providers
network: true
overview: 'Bible Gateway is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Bible, Online Scripture, Audio Bibles, and Reading Plans.


  Bible Gateway''s developer surface includes support, getting-started guide, engineering blog, and 16 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 14.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.21
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 51.8
    operational_transparency: 14.3
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bible Gateway Domain Security
  slug: biblegateway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bible Gateway Vulnerability Disclosure
  slug: biblegateway-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: biblegateway
tags:
- Bible
- Online Scripture
- Audio Bibles
- Reading Plans
website: https://biblegateway.com/
---
