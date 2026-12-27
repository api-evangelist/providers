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
  href: https://artifacts.apis.io/trustyou/security/trustyou-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/trustyou-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trustyou/well-known/trustyou-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trustyou-security.txt
- group: agent
  href: https://artifacts.apis.io/trustyou/well-known/trustyou-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trustyou-well-known.yml
- group: other
  href: https://artifacts.apis.io/trustyou/hosts/trustyou-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trustyou-hosts.yml
- group: other
  href: https://artifacts.apis.io/trustyou/vendors/trustyou-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trustyou-vendors.yml
- group: build
  href: https://artifacts.apis.io/trustyou/packages/trustyou-packages.yml
  title: ''
  type: SDKs
  url: packages/trustyou-packages.yml
- group: build
  href: https://artifacts.apis.io/trustyou/packages/trustyou-packages.yml
  title: ''
  type: Packages
  url: packages/trustyou-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trustyou.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trustyou.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.trustyou.com/press/
- group: start
  title: ''
  type: Login
  url: https://dashboard.trustyou.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trustyou
- group: auth
  href: https://artifacts.apis.io/trustyou/security/trustyou-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trustyou-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trustyou/security/trustyou-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustyou-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trustyou.com/
- group: operate
  title: ''
  type: Support
  url: https://support.cxp.trustyou.com/hc/en-us/
- group: company
  title: ''
  type: Blog
  url: https://www.trustyou.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trustyou.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trustyou.com/terms-conditions/
- group: other
  title: ''
  type: Imprint
  url: https://www.trustyou.com/imprint/
coverage:
  checked: '2026-11-17'
  detail: TrustYou documentation pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://www.trustyou.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: TrustYou provides AI‑powered hospitality software that helps hotels understand and engage guests throughout their journey. Their platform combines guest feedback, reputation management, and data‑driven insights to improve experience, increase bookings, and drive revenue. TrustYou’s solutions include a Customer Experience Platform, a Customer Data Platform, AI agents, and analytics tools, serving hospitality operators worldwide.
image: https://www.trustyou.com/hubfs/homepage-2026/og-homepage-2026.png
layout: provider
modified: '2026-11-16'
name: TrustYou
nav: Providers
network: true
overview: 'TrustYou is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Artificial Intelligence, Guest Experience, Data Analytics, and Software-as-a-Service.


  TrustYou''s developer surface includes pricing, support, engineering blog, and 17 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 19.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.61
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 60.7
    operational_transparency: 28.6
  previous_composite: 20.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TrustYou Domain Security
  slug: trustyou-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TrustYou Vulnerability Disclosure
  slug: trustyou-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: trustyou
tags:
- Hospitality
- Artificial Intelligence
- Guest Experience
- Data Analytics
- Software-as-a-Service
website: https://www.trustyou.com/
---
