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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/newfrontinsurance-com/hosts/newfrontinsurance-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/newfrontinsurance-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/newfrontinsurance-com/vendors/newfrontinsurance-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/newfrontinsurance-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.newfront.com:443/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.newfront.com:443/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.newfront.com:443/news
- group: other
  title: ''
  type: Leadership
  url: https://www.newfront.com:443/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.newfront.com:443/blog
- group: auth
  href: https://artifacts.apis.io/newfrontinsurance-com/security/newfrontinsurance-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newfrontinsurance-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://newfrontinsurance.com
- group: commercial
  href: https://artifacts.apis.io/newfrontinsurance-com/terms/newfrontinsurance-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/newfrontinsurance-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/newfrontinsurance-com/privacy/newfrontinsurance-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/newfrontinsurance-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/newfrontinsurance-com/eligibility/newfrontinsurance-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/newfrontinsurance-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/newfrontinsurance-com/ai-preferences/newfrontinsurance-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/newfrontinsurance-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/newfrontinsurance-com/data-license/newfrontinsurance-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/newfrontinsurance-com-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: http://newfrontinsurance.com
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Newfront is a modern business insurance and benefits brokerage that offers a range of insurance products, total rewards solutions, and retirement services. It combines a technology‑native approach with the global expertise of its parent company WTW to serve clients across various industries. The firm provides digital tools for onboarding, data‑driven placement, and continuous service through a secure platform.
image: https://images.ctfassets.net/m4mgwg0yt3ze/3JS4MPJdhYBdAe232VGAbN/bae91f28f9bd72939808783d0d71a8f7/share-image-v2.jpg
layout: provider
modified: '2026-10-22'
name: Newfront
nav: Providers
network: true
overview: 'Newfront is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Business Insurance, Benefits Brokerage, Total Rewards, Retirement Services, and Technology.


  Newfront''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 16.6
      score: 4.3
      weight: 0.15
    base: 10.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.25
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 1.2
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/newfrontinsurance-com/newfrontinsurance-com-2026-11-03T140152.png
security:
- kind: domain-security
  name: Newfront Domain Security
  slug: newfrontinsurance-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: newfrontinsurance-com
tags:
- Business Insurance
- Benefits Brokerage
- Total Rewards
- Retirement Services
- Technology
- Risk Management
- WTW
website: http://newfrontinsurance.com
---
