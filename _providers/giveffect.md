---
access_model:
  confidence: high
  label: Enterprise (free trial) · Requires approval
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - https://www.giveffect.com/pricing
  - https://www.giveffect.com/faq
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
- description: Giveffect's "open API" is available on the enterprise Ultimate+ plan and provides programmatic access to platform data (donors, donations, volunteers, campaigns, and events). It is explicitly carved o
  name: Giveffect API
  slug: giveffect-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/giveffect/rate-limits/giveffect-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/giveffect-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/giveffect/security/giveffect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/giveffect-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/giveffect/security/giveffect-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/giveffect-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/giveffect/llms/giveffect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/giveffect-llms.txt
- group: commercial
  href: https://artifacts.apis.io/giveffect/plans/giveffect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/giveffect-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/giveffect/changelog/giveffect-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/giveffect-changelog.yml
- group: design
  href: https://artifacts.apis.io/giveffect/conventions/giveffect-conventions.yml
  title: ''
  type: Conventions
  url: conventions/giveffect-conventions.yml
- group: design
  href: https://artifacts.apis.io/giveffect/conformance/giveffect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/giveffect-conformance.yml
- group: design
  href: https://artifacts.apis.io/giveffect/lifecycle/giveffect-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/giveffect-lifecycle.yml
- group: company
  title: ''
  type: Blog
  url: https://www.giveffect.com/nonprofit-resource-center
- group: company
  title: ''
  type: BlogRSS
  url: https://www.giveffect.com/nonprofit-resource-center/feed/
- group: operate
  title: ''
  type: FAQ
  url: https://www.giveffect.com/faq
- group: company
  title: ''
  type: Website
  url: https://www.giveffect.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.giveffect.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.giveffect.com
- group: start
  title: ''
  type: Login
  url: https://app.giveffect.com
- group: operate
  title: ''
  type: Support
  url: https://www.giveffect.com/schedule-a-call
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.giveffect.com/terms-of-use-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.giveffect.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.giveffect.com/security
- group: commercial
  href: https://artifacts.apis.io/giveffect/terms/giveffect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/giveffect-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/giveffect/privacy/giveffect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/giveffect-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/giveffect/compliance/giveffect-compliance.yml
  title: ''
  type: Attestations
  url: compliance/giveffect-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/giveffect/data-license/giveffect-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/giveffect-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Giveffect's API is a paid feature of the Ultimate+ tier only — the Ultimate pricing card reads "All system features (excludes open API)" — and https://www.giveffect.com/api 302s to the customer sign-in page, so the reference requires an active subscription; api.giveffect.com is live and answers JSON but returns its 404 envelope for /openapi.json, /swagger.json, /api-docs, /graphql, /mcp and every /.well-known/ path.
  evidence:
  - status: 302
    url: https://www.giveffect.com/api
  - status: 404
    url: https://api.giveffect.com/openapi.json
  - status: 200
    url: https://api.giveffect.com/
  - status: 200
    url: https://www.giveffect.com/pricing
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: 'Giveffect is an all-in-one nonprofit management platform that combines ten seamlessly connected systems into a single suite for charitable organizations: constituent relationship management (CRM), online fundraising and donation processing, peer-to-peer and event fundraising, volunteer management, membership management, email and marketing communications, wealth screening and major-gifts tools, website building, and smart automation and workflows. Giveffect exposes an optional "open API" on its enterprise (Ultimate+) tier for integrating the platform''s donor, donation, volunteer, and campaign data with external systems, and ships prebuilt integrations with QuickBooks Online, DonorSearch, Double the Donation, Zoom, The Giving Block, and Ez Scan. The company was surfaced as a Y Combinator portfolio company and enriched into the API Evangelist network.'
image: https://www.giveffect.com/assets/og_gesplash.jpg
layout: provider
modified: '2026-08-13'
name: Giveffect
nav: Providers
network: true
overview: 'Giveffect is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Non-Profit, Fundraising, CRM, and Donations.


  Giveffect''s developer surface includes changelog, engineering blog, FAQ, pricing, signup flow, support, and 18 more developer resources.'
plans:
- name: Giveffect Plans Pricing
  plan_count: 3
  slug: giveffect-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Giveffect Rate Limits
  slug: giveffect-rate-limits
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 29.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.12
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 32.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/giveffect/giveffect-2026-07-25T215843.png
security:
- kind: authentication
  name: Giveffect Authentication
  slug: giveffect-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Giveffect Domain Security
  slug: giveffect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Giveffect Vulnerability Disclosure
  slug: giveffect-vulnerability-disclosure
  summary_line: Hackerone
slug: giveffect
tags:
- Company
- Non-Profit
- Fundraising
- CRM
- Donations
- Volunteer Management
- Marketing Automation
- Software-as-a-Service
website: https://www.giveffect.com
---
