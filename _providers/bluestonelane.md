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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL endpoint for Bluestonelane shop.
  name: Bluestonelane GraphQL API
  slug: bluestonelane-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/bluestonelane/llms/bluestonelane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bluestonelane-llms.txt
- group: agent
  href: https://artifacts.apis.io/bluestonelane/well-known/bluestonelane-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bluestonelane-well-known.yml
- group: other
  href: https://artifacts.apis.io/bluestonelane/hosts/bluestonelane-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bluestonelane-hosts.yml
- group: other
  href: https://artifacts.apis.io/bluestonelane/vendors/bluestonelane-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bluestonelane-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bluestonelane.com/policies/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bluestonelane.com/policies/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://bluestonelane.com/press/
- group: start
  title: ''
  type: Login
  url: https://shop.bluestonelane.com/account/login
- group: auth
  href: https://artifacts.apis.io/bluestonelane/security/bluestonelane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluestonelane-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bluestonelane.com
- group: company
  title: ''
  type: Blog
  url: https://bluestonelane.com/blog/
- group: company
  title: ''
  type: About
  url: https://bluestonelane.com/about/
- group: company
  title: ''
  type: Careers
  url: https://bluestonelane.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://bluestonelane.com/contact/
- group: commercial
  href: https://artifacts.apis.io/bluestonelane/terms/bluestonelane-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bluestonelane-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bluestonelane/privacy/bluestonelane-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bluestonelane-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bluestonelane/eligibility/bluestonelane-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bluestonelane-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bluestonelane/ai-preferences/bluestonelane-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bluestonelane-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bluestonelane/data-license/bluestonelane-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bluestonelane-data-license.yml
created: '2026-09-29'
description: Bluestone Lane is an Australian‑origin coffee brand operating cafés across the United States. It offers ethically‑sourced, meticulously‑roasted coffee beans, a subscription service, wholesale programs, and a loyalty app that rewards frequent customers. The company emphasizes sustainable packaging, community‑centric café experiences, and corporate coffee solutions for businesses. While it runs a robust retail e‑commerce site and provides corporate coffee services, it does not currently expose a public API for external developers. The brand focuses on quality, sustainability, and a distinctive Australian café culture brought to American neighborhoods.
image: https://bluestonelane.com/wp-content/uploads/2022/02/BL201218306777-1-scaled.jpg
layout: provider
modified: '2026-09-29'
name: Bluestonelane
nav: Providers
network: true
overview: 'Bluestonelane is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Coffee, Retail, Subscription, and Sustainability.


  Bluestonelane''s developer surface includes engineering blog and 18 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 16.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.49
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 15.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bluestonelane/bluestonelane-2026-10-11T102510.png
security:
- kind: domain-security
  name: Bluestonelane Domain Security
  slug: bluestonelane-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bluestonelane
tags:
- Company
- Coffee
- Retail
- Subscription
- Sustainability
website: https://bluestonelane.com
---
