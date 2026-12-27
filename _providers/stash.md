---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
api_count: 1
apis:
- description: Stash provides a mobile-first investing and banking platform enabling fractional share purchases, automated smart portfolio management, retirement accounts, and a Stock-Back debit card. The platform i
  name: Stash Investing API
  slug: stash-investing-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://stash.com
- group: auth
  href: https://artifacts.apis.io/stash/security/stash-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stash-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stash/security/stash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stash-domain-security.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/stash/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/stash/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/stash/refs/heads/main/finops/finops.yml
- group: operate
  title: ''
  type: Status
  url: https://status.stash.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stash.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stash.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.stashinvest.com/security
- group: company
  title: ''
  type: Blog
  url: https://www.stash.com/learn
- group: company
  title: ''
  type: EngineeringBlog
  url: https://medium.com/stash-engineering
- group: company
  title: ''
  type: Press
  url: https://www.stash.com/press
- group: other
  href: https://artifacts.apis.io/stash/compliance/stash-compliance.yml
  title: ''
  type: Attestations
  url: compliance/stash-compliance.yml
created: '2026-06-13'
description: Stash is an investing and banking app that enables fractional share investing, automated portfolio building, bank account management with a Stock-Back debit card, custodial accounts for minors, IRA retirement accounts, and financial education content. Stash serves over one million customers and has $4.3 billion under management, offering subscription-based access to a hybrid DIY and robo-advisor investing experience starting at $3 per month.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stash.png
layout: provider
modified: '2026-09-16'
name: Stash
nav: Providers
network: true
overview: 'Stash is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Investing, Banking, Fractional Shares, and Portfolio Management.


  Stash''s developer surface includes status page, engineering blog, and 12 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 27
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 20.4
      score: 10.1
      weight: 0.15
    base: 14.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.49
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 10.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stash/stash-2026-06-20T194517.png
security:
- kind: domain-security
  name: Stash Domain Security
  slug: stash-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Stash Trust Center
  slug: stash-trust-center
  summary_line: PCI DSS
slug: stash
tags:
- Fintech
- Investing
- Banking
- Fractional Shares
- Portfolio Management
- Financial Education
- Robo-Advisor
- Stock-Back
- Custodial Accounts
- IRA
website: https://stash.com
---
