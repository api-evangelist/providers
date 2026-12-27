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
  href: https://artifacts.apis.io/sasken-communications/hosts/sasken-communications-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sasken-communications-hosts.yml
- group: other
  href: https://artifacts.apis.io/sasken-communications/vendors/sasken-communications-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sasken-communications-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sasken.com/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sasken.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sasken.com/insights/success-stories/pricing-elasticity-analysis
- group: company
  title: ''
  type: Newsroom
  url: https://www.sasken.com/news
- group: company
  title: ''
  type: Blog
  url: https://blog.sasken.com
- group: auth
  href: https://artifacts.apis.io/sasken-communications/security/sasken-communications-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sasken-communications-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sasken.com/
- group: commercial
  href: https://artifacts.apis.io/sasken-communications/terms/sasken-communications-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sasken-communications-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sasken-communications/privacy/sasken-communications-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sasken-communications-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/sasken-communications/data-license/sasken-communications-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sasken-communications-data-license.yml
coverage:
  checked: '2026-10-26'
  detail: No public developer portal or API documentation was found on the company website.
  evidence:
  - status: 200
    url: https://www.sasken.com
  reason: no-developer-program
  state: none
created: '2026-10-26'
description: Sasken Communications provides integrated communication solutions, including network infrastructure, IoT connectivity, and managed services for enterprises. Founded with a focus on innovation, the company leverages advanced technologies to deliver reliable, scalable, and secure communication platforms that enable digital transformation across industries.
layout: provider
modified: '2026-10-26'
name: Sasken Communications
nav: Providers
network: true
overview: 'Sasken Communications is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Communications, IoT, Enterprise, and Networks.


  Sasken Communications'' developer surface includes pricing, engineering blog, and 10 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.68
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sasken-communications/sasken-communications-2026-11-03T142724.png
security:
- kind: domain-security
  name: Sasken Communications Domain Security
  slug: sasken-communications-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sasken-communications
tags:
- Company
- Communications
- IoT
- Enterprise
- Networks
website: https://www.sasken.com/
---
