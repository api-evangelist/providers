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
  href: https://artifacts.apis.io/kayako/hosts/kayako-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kayako-hosts.yml
- group: other
  href: https://artifacts.apis.io/kayako/vendors/kayako-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kayako-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kayako.com/about/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://support.kayako.com
- group: auth
  title: ''
  type: Security
  url: https://kayako.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: http://www.kayako.com/about/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.kayako.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.kayako.com/api/v1/reference/introduction/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.kayako.com/category/1587-kayako-getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kayako
- group: auth
  href: https://artifacts.apis.io/kayako/security/kayako-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kayako-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kayako.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.kayako.com/
- group: company
  title: ''
  type: Blog
  url: https://kayako.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://kayako.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/kayako/terms/kayako-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kayako-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kayako/privacy/kayako-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kayako-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kayako/eligibility/kayako-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kayako-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kayako/ai-preferences/kayako-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kayako-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kayako/data-license/kayako-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kayako-data-license.yml
created: '2026-10-26'
description: Kayako provides an AI‑powered help desk and customer support platform for SaaS businesses. Its solution combines ticketing, live chat, email automation, knowledge base, and shared inbox features, all enhanced with machine‑learning to route, suggest replies, and prioritize issues. Serving over 10,000 support professionals across 300+ companies, Kayako aims to reduce response times, improve CSAT, and lower support costs through intelligent automation and omnichannel experiences.
image: https://kayako.com/wp-content/uploads/2024/11/Tkets-1.png
layout: provider
modified: '2026-10-26'
name: Kayako
nav: Providers
network: true
overview: 'Kayako is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Service, Artificial Intelligence, Software-as-a-Service, and Help Desk.


  Kayako''s developer surface includes support, API reference, getting-started guide, documentation, engineering blog, pricing, and 14 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 23.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.3
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kayako/kayako-2026-11-03T134334.png
security:
- kind: domain-security
  name: Kayako Domain Security
  slug: kayako-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kayako
tags:
- Company
- Customer Service
- Artificial Intelligence
- Software-as-a-Service
- Help Desk
website: https://kayako.com/
---
