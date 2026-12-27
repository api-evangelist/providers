---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/vouchwealth-com/hosts/vouchwealth-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vouchwealth-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vouchwealth-com/vendors/vouchwealth-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vouchwealth-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vouchwealth-com/security/vouchwealth-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vouchwealth-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vouchwealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vouchwealth.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.vouchwealth.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.vouchwealth.com/privacy
coverage:
  checked: '2026-12-24'
  detail: vouchwealth.com is a two-page pre-launch consumer app site (homepage waitlist and privacy policy per its sitemap) with no docs, developer portal or API reference, and robots.txt disallows its internal /api/ path.
  evidence:
  - status: 200
    url: https://www.vouchwealth.com/
  - status: 200
    url: https://www.vouchwealth.com/sitemap.xml
  - status: 404
    url: https://www.vouchwealth.com/docs
  - status: 404
    url: https://www.vouchwealth.com/developers
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Vouch (Vouch Technologies Private Limited, Jaipur, India; trading as Vouch Wealth, an AMFI-registered Mutual Fund Distributor, ARN-372626) is a Y Combinator-backed consumer wealth app that analyzes a person's mutual fund investments with read-only access, spots gaps such as fund overlap and fees, and builds a plan around their goals, with an AI assistant that proposes fund switches the user must approve. It is pre-launch (waitlist, iPhone and Android) and publishes no public developer API.
image: https://www.vouchwealth.com/opengraph-image.png?opengraph-image.3xtndjoo36j3i.png
layout: provider
modified: '2026-12-24'
name: Vouch
nav: Providers
network: true
overview: Vouch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wealth Management, Mutual Funds, Personal Finance, and Fintech.
plans:
- name: Vouch Plans Pricing
  plan_count: 0
  slug: vouchwealth-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Vouch Rate Limits
  slug: vouchwealth-com-rate-limits
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vouch Domain Security
  slug: vouchwealth-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vouchwealth-com
tags:
- Company
- Wealth Management
- Mutual Funds
- Personal Finance
- Fintech
- India
- Artificial Intelligence
website: https://www.vouchwealth.com/
---
