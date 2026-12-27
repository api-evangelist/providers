---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/auctria/plans/auctria-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/auctria-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/auctria/llms/auctria-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auctria-llms.txt
- group: agent
  href: https://artifacts.apis.io/auctria/well-known/auctria-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/auctria-well-known.yml
- group: other
  href: https://artifacts.apis.io/auctria/hosts/auctria-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auctria-hosts.yml
- group: other
  href: https://artifacts.apis.io/auctria/vendors/auctria-vendors.yml
  title: ''
  type: Vendors
  url: vendors/auctria-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.auctria.com/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.auctria.com/webinar/getting-started-with-auctria
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Auctria
- group: auth
  href: https://artifacts.apis.io/auctria/security/auctria-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auctria-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.auctria.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.auctria.com/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.auctria.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.auctria.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.auctria.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/7817344
- group: operate
  title: ''
  type: Support
  url: https://www.auctria.com/contact/
- group: commercial
  href: https://artifacts.apis.io/auctria/terms/auctria-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/auctria-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/auctria/privacy/auctria-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/auctria-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/auctria/eligibility/auctria-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/auctria-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/auctria/data-license/auctria-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/auctria-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: The developer portal at https://www.auctria.com/developers loads a JavaScript‑rendered single‑page app, preventing machine‑readable discovery of an OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.auctria.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: Auctria provides a cloud‑based fundraising platform that helps nonprofits run auctions, ticketed events, and donation campaigns. Its solution includes event websites, payment processing, mobile apps, and analytics to streamline donor engagement and maximize fundraising outcomes. The platform is designed for ease of use, offering tools for event creation, ticket sales, auction management, and comprehensive reporting, all accessible via a web interface.
image: https://www.auctria.com/logo.png
layout: provider
modified: '2026-10-27'
name: Auctria
nav: Providers
network: true
overview: 'Auctria is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fundraising, Non-Profit, Software-as-a-Service, and Auctions.


  Auctria''s developer surface includes getting-started guide, documentation, pricing, engineering blog, support, and 15 more developer resources.'
plans:
- name: Auctria Plans Pricing
  plan_count: 3
  slug: auctria-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 24.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.28
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 26.7
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/auctria/auctria-2026-11-03T121305.png
security:
- kind: domain-security
  name: Auctria Domain Security
  slug: auctria-domain-security
  summary_line: TLSv1.3 · DMARC
slug: auctria
tags:
- Company
- Fundraising
- Non-Profit
- Software-as-a-Service
- Auctions
website: https://www.auctria.com/
---
