---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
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
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://indigov.com
- group: company
  title: ''
  type: Blog
  url: https://indigov.com/town-hall
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://indigov.com/pages/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://indigov.com/form/customer-support
- group: auth
  title: ''
  type: Security
  url: https://indigov.com/pages/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/indigov/security/indigov-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/indigov-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/indigov/security/indigov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indigov-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/indigov-us
- group: start
  title: ''
  type: Login
  url: https://app.indigov.com/auth/signin
- group: build
  href: https://artifacts.apis.io/indigov/packages/indigov-packages.yml
  title: ''
  type: Packages
  url: packages/indigov-packages.yml
- group: agent
  href: https://artifacts.apis.io/indigov/llms/indigov-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/indigov-llms.txt
- group: commercial
  href: https://artifacts.apis.io/indigov/plans/indigov-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/indigov-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/indigov/rate-limits/indigov-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/indigov-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/indigov/conformance/indigov-conformance.yml
  title: ''
  type: Conformance
  url: conformance/indigov-conformance.yml
- group: other
  href: https://artifacts.apis.io/indigov/privacy/indigov-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/indigov-privacy-policy.yml
coverage:
  checked: '2026-08-13'
  detail: Indigov ships a government CRM as an end-user product only — its complete sitemap has no developer, API, docs or pricing route, api./developer./docs.indigov.com do not resolve, and the customer app at app.indigov.com returns a hard 404 for /openapi.json, /graphql, /mcp and every /.well-known/ path.
  evidence:
  - status: 404
    url: https://indigov.com/developers
  - status: 404
    url: https://app.indigov.com/openapi.json
  - status: 404
    url: https://app.indigov.com/.well-known/agent-card.json
  - status: 200
    url: https://indigov.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Indigov is a constituent relationship management (CRM) platform purpose-built for government — U.S. Congressional offices, state legislatures, and municipal agencies — that unifies inbound constituent communications from email, web forms, SMS, social media, phone, and scanned mail into a single cross-organizational inbox. It layers casework tracking, constituent routing, smart tagging, and mass-email triage with rapid response, plus a customer data platform for sentiment and engagement analytics and an award-winning mobile app for field staff. Indigov serves government offices across 35 states and 2 territories and was acquired by Granicus, joining its Government Experience Cloud (GXC). It was surfaced as a portfolio company of 8vc and added to the API Evangelist network for enrichment.
image: https://dj5q4o1v0zqkl.cloudfront.net/indigov_social_share_34443d1656.jpg
layout: provider
modified: '2026-08-13'
name: Indigov
nav: Providers
network: true
overview: 'Indigov is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, GovTech, Constituent Relationship Management, and CRM.


  Indigov''s developer surface includes engineering blog, support, and 13 more developer resources.'
plans:
- name: Indigov Plans Pricing
  plan_count: 0
  slug: indigov-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Indigov Rate Limits
  slug: indigov-rate-limits
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 13.3
      score: 22.8
      weight: 0.15
    base: 15.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.09
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 17.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/indigov/indigov-2026-07-25T222319.png
security:
- kind: domain-security
  name: Indigov Domain Security
  slug: indigov-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Indigov Vulnerability Disclosure
  slug: indigov-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: indigov
tags:
- Company
- Government
- GovTech
- Constituent Relationship Management
- CRM
- Civic Technology
- Casework
- Constituent Communications
- Customer Data Platform
- Public Sector
website: https://indigov.com
---
