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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/smartpath/plans/smartpath-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smartpath-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.joinsmartpath.com/
- group: auth
  href: https://artifacts.apis.io/smartpath/security/smartpath-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/smartpath-trust-center.yml
- group: other
  href: https://artifacts.apis.io/smartpath/hosts/smartpath-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/smartpath-hosts.yml
- group: other
  href: https://artifacts.apis.io/smartpath/vendors/smartpath-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/smartpath-vendors.yml
- group: auth
  href: https://artifacts.apis.io/smartpath/security/smartpath-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartpath-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joinsmartpath.com
- group: company
  title: ''
  type: Blog
  url: https://www.joinsmartpath.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.joinsmartpath.com/news-press
- group: commercial
  title: ''
  type: Pricing
  url: https://www.joinsmartpath.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinsmartpath.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinsmartpath.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.joinsmartpath.com/faqs
- group: operate
  title: ''
  type: Contact
  url: https://www.joinsmartpath.com/contact
- group: auth
  title: ''
  type: Security
  url: https://www.joinsmartpath.com/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.joinsmartpath.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smartpath-financial/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/smartpathfin
created: '2026-12-23'
description: SmartPath, Inc. is an Atlanta-based financial education company offering SmartPath Learn, live and on-demand personal finance classes, and SmartPath Coach, one-on-one coaching with licensed fiduciary financial professionals, sold to employers, retirement plan advisors, brokers, banks, credit unions and fintech companies. Its FAQ states it has an API giving partners access to its content plus embeddable content options, but no public API documentation is published. Investment advisory services are offered through SmartPath Advisors, LLC, an SEC registered investment adviser.
image: https://cdn.prod.website-files.com/64f205445005fd88ad5ca350/6500b318283ad6f18b0b8f6d_opengraph.webp
layout: provider
modified: '2026-12-23'
name: SmartPath
nav: Providers
network: true
overview: 'SmartPath is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Education, Employee Benefits, Retirement Planning, Fintech, and Broker Services.


  SmartPath''s developer surface includes engineering blog, pricing, support, and 15 more developer resources.'
plans:
- name: SmartPath Plans Pricing
  plan_count: 2
  slug: smartpath-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: SmartPath Rate Limits
  slug: smartpath-rate-limits
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 18.4
      score: 24.6
      weight: 0.15
    base: 17.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.93
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SmartPath Domain Security
  slug: smartpath-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SmartPath Trust Center
  slug: smartpath-trust-center
  summary_line: SOC 2 Type II
slug: smartpath
tags:
- Financial Education
- Employee Benefits
- Retirement Planning
- Fintech
- Broker Services
- Employer Solutions
- Financial Wellness
- Coaching
website: https://www.joinsmartpath.com
---
