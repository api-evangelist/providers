---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
- description: Developer portal for Westlaw APIs and integration resources.
  name: Westlaw API
  slug: westlaw-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/westlaw/plans/westlaw-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/westlaw-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://legal.thomsonreuters.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/westlaw/hosts/westlaw-hosts.yml
  title: ''
  type: Hosts
  url: hosts/westlaw-hosts.yml
- group: other
  href: https://artifacts.apis.io/westlaw/vendors/westlaw-vendors.yml
  title: ''
  type: Vendors
  url: vendors/westlaw-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thomsonreuters.com/en/terms-of-use.html
- group: operate
  title: ''
  type: Support
  url: https://legal.thomsonreuters.com/en/support
- group: build
  title: ''
  type: SDKs
  url: https://legal.thomsonreuters.com/en/products/practical-law/government/libraries
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thomsonreuters.com/en/privacy-statement
- group: commercial
  title: ''
  type: Pricing
  url: https://legal.thomsonreuters.com/en/westlaw/plans-and-pricing
- group: company
  title: ''
  type: Newsroom
  url: https://legal.thomsonreuters.com/en/insights/reports/2025-state-of-corporate-law-department-report/media
- group: start
  title: ''
  type: Login
  url: https://community.thomsonreuters.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://legal.thomsonreuters.com/en/products/highq/whats-new
- group: company
  title: ''
  type: Blog
  url: https://legal.thomsonreuters.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://legal.thomsonreuters.com/en/insights/white-papers/building-digital-trust-into-your-onboarding-tech-stack
- group: docs
  title: ''
  type: Documentation
  url: https://developers.thomsonreuters.com/
- group: auth
  href: https://artifacts.apis.io/westlaw/security/westlaw-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/westlaw-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://legal.thomsonreuters.com/en/westlaw
- group: other
  href: https://artifacts.apis.io/westlaw/privacy/westlaw-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/westlaw-privacy-policy.yml
coverage:
  checked: 2026-09-23
  detail: Developer portal renders JavaScript and provides no machine‑readable OpenAPI, GraphQL, AsyncAPI, or WSDL specifications.
  evidence:
  - status: 200
    url: https://developers.thomsonreuters.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-23'
description: Westlaw, a Thomson Reuters legal research platform, provides AI‑enhanced tools, extensive case law, statutes, and practical guidance for law firms, businesses, and government agencies. Leveraging over 175 years of legal expertise, Westlaw delivers trusted research, drafting assistance, and compliance solutions across a wide range of practice areas.
image: https://legal.thomsonreuters.com/content/dam/ue/en-us/images/og-image/243454.png.transform/rect-768/q90/image.png
layout: provider
modified: '2026-10-06'
name: Westlaw
nav: Providers
network: true
overview: 'Westlaw is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Research, Artificial Intelligence, Thomson Reuters, and Westlaw.


  Westlaw''s developer surface includes support, pricing, changelog, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
plans:
- name: Westlaw Plans Pricing
  plan_count: 3
  slug: westlaw-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 26.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.3
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 58.9
    operational_transparency: 14.3
  previous_composite: 25.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/westlaw/westlaw-2026-10-11T194331.png
security:
- kind: domain-security
  name: Westlaw Domain Security
  slug: westlaw-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: westlaw
tags:
- Legal Tech
- Research
- Artificial Intelligence
- Thomson Reuters
- Westlaw
website: https://legal.thomsonreuters.com/en/westlaw
---
