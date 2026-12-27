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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/pushpay/conformance/pushpay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pushpay-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pushpay/well-known/pushpay-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pushpay-security.txt
- group: agent
  href: https://artifacts.apis.io/pushpay/well-known/pushpay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pushpay-well-known.yml
- group: other
  href: https://artifacts.apis.io/pushpay/hosts/pushpay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pushpay-hosts.yml
- group: other
  href: https://artifacts.apis.io/pushpay/vendors/pushpay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pushpay-vendors.yml
- group: build
  href: https://artifacts.apis.io/pushpay/packages/pushpay-packages.yml
  title: ''
  type: SDKs
  url: packages/pushpay-packages.yml
- group: build
  href: https://artifacts.apis.io/pushpay/packages/pushpay-packages.yml
  title: ''
  type: Packages
  url: packages/pushpay-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://pushpay.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pushpay.com/legal-center/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://pushpay.com/resources/press/
- group: start
  title: ''
  type: GettingStarted
  url: https://pushpay.com/get-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://pushpay.com/product/releases/
- group: start
  title: ''
  type: DeveloperPortal
  url: http://docs.pushpay.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pushpay
- group: auth
  href: https://artifacts.apis.io/pushpay/security/pushpay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pushpay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pushpay/security/pushpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pushpay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pushpay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pushpay.com/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://pushpay.com/product/pricing/
- group: company
  title: ''
  type: Blog
  url: https://pushpay.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://pushpay.com/support/
coverage:
  checked: '2026-11-15'
  detail: Developer documentation is a JavaScript‑rendered HTML site with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://pushpay.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Pushpay provides a church engagement platform that enables churches to accept donations, manage giving, and engage members through a unified mobile and web experience. The platform offers tools such as ChurchStaq, ParishStaq, and MAS for administration, along with integrations, analytics, and a secure payment infrastructure. Over 14,000 churches use Pushpay to streamline giving, improve donor development, and grow their congregations.
layout: provider
modified: '2026-11-15'
name: Church Community Builder (Pushpay)
nav: Providers
network: true
overview: 'Church Community Builder (Pushpay) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Church Giving, Church Management Software, Digital Giving, Mobile App, and Donor Management.


  Church Community Builder (Pushpay)''s developer surface includes getting-started guide, changelog, documentation, pricing, engineering blog, support, and 15 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    base: 22.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.89
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 28.6
  previous_composite: 24.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Church Community Builder (Pushpay) Domain Security
  slug: pushpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Church Community Builder (Pushpay) Vulnerability Disclosure
  slug: pushpay-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pushpay
tags:
- Church Giving
- Church Management Software
- Digital Giving
- Mobile App
- Donor Management
- Volunteer Management
- Live Streaming
website: https://pushpay.com/
---
