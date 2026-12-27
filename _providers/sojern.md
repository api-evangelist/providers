---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.sojern.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://sojern.com
- group: company
  title: ''
  type: About
  url: https://www.sojern.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.sojern.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sojern.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sojern.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sojern.com/legal
- group: operate
  title: ''
  type: Support
  url: https://www.sojern.com/contact
- group: operate
  title: Sojern Portal Knowledge Base
  type: HelpCenter
  url: https://sojernportal.zendesk.com/hc/en-us
- group: start
  title: Getting Started with the Sojern Portal
  type: GettingStarted
  url: https://sojernportal.zendesk.com/hc/en-us/categories/17486414747028-Getting-Started
- group: docs
  title: Sojern Technology Specifications for Partners
  type: Documentation
  url: https://www.sojern.com/legal/partner-documentation
- group: start
  title: ''
  type: Login
  url: https://portal.sojern.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sojern
- group: auth
  title: Sojern Privacy Center (DAA/DAAC/EDAA, EU-U.S. DPF, GDPR, U.S. state privacy)
  type: Compliance
  url: https://www.sojern.com/privacy
- group: design
  href: https://artifacts.apis.io/sojern/conformance/sojern-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sojern-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/sojern/plans/sojern-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sojern-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sojern/rate-limits/sojern-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sojern-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/sojern/llms/sojern-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sojern-llms.txt
- group: auth
  href: https://artifacts.apis.io/sojern/security/sojern-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sojern-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sojern/terms/sojern-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sojern-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sojern/privacy/sojern-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sojern-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sojern/eligibility/sojern-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sojern-eligibility.yml
coverage:
  checked: '2026-08-12'
  detail: 'Sojern runs no developer program at all — api.sojern.com is live but 404s every spec path, the only public technical document is a legal "Technology Specifications for Partners" page describing a JavaScript pixel and a server-to-server postback, and the sole machine-readable contract is the customer portal''s Hasura GraphQL backend, which answers anonymous callers with "introspection is disabled for role: anonymous".'
  evidence:
  - status: 404
    url: https://api.sojern.com/openapi.json
  - status: 200
    url: https://portal.sojern.com/backend/v1/graphql
  - status: 404
    url: https://www.sojern.com/.well-known/agent-card.json
  - status: 200
    url: https://sojernportal.zendesk.com/api/v2/help_center/articles/search.json?query=api
  - status: 200
    url: https://www.sojern.com/legal/partner-documentation
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Sojern is an AI-powered digital marketing platform built for the hospitality and travel industry. Powered by the Sojern Traveler Ecosystem, it unifies real-time traveler intent data, AI-driven audience predictions, and multichannel media activation across display, social, video, connected TV, SEM, metasearch, email, and native channels to help hotels, destinations, attractions, airlines, and agencies drive direct bookings, improve ROI, and grow guest loyalty. The platform spans audiences, creative services, activation, optimization, measurement, and attribution, plus guest-experience tools. Sojern publishes no public developer program: there is no developer portal, no API reference and no machine-readable contract. Its integration surface is the partner-side Sojern Universal Pixel and server-to-server postback described in its Technology Specifications for Partners, while the customer portal is backed by an authenticated GraphQL endpoint whose introspection is disabled for
  anonymous callers. This is a company profile in the API Evangelist network.'
image: https://cdn.prod.website-files.com/62f4d9f104e0675aa0d8401e/63a3caf0ed595569eb075b4d_Hotels-11.webp
layout: provider
modified: '2026-10-06'
name: Sojern
nav: Providers
network: true
overview: 'Sojern is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Hospitality, Marketing, and Advertising.


  Sojern''s developer surface includes engineering blog, pricing, support, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: Sojern Plans Pricing
  plan_count: 7
  slug: sojern-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Sojern Rate Limits
  slug: sojern-rate-limits
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 29.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.4
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 30.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sojern/sojern-2026-09-02T160103.png
security:
- kind: domain-security
  name: Sojern Domain Security
  slug: sojern-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sojern
tags:
- Company
- Travel
- Hospitality
- Marketing
- Advertising
- AdTech
- MarTech
- Travel Marketing
- Audiences
- Data
website: https://sojern.com
---
