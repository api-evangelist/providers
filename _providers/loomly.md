---
access_model:
  confidence: high
  gated: none
  gated_conflict: 'x-api-posture: private but 2 published API entries'
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public, read-only, unauthenticated JSON API for the Loomly status page, exposing overall system state, the four service components (Publishing, Analytics, Interactions, Website) and paginated incident
  name: Loomly Status API
  slug: loomly-status-api
- description: Loomly operates an OAuth 2.0 protected platform API that backs its Zapier app — 12 triggers (new post, post state updated, post publish successful/failed/required, new comment, new quick post, new cus
  name: Loomly Platform API (partner-gated)
  slug: loomly-platform-api
artifact_total: 10
common:
- group: company
  title: ''
  type: Website
  url: https://www.loomly.com
- group: docs
  title: ''
  type: Documentation
  url: https://loomly.zendesk.com/hc/en-us/
- group: start
  title: ''
  type: GettingStarted
  url: https://loomly.zendesk.com/hc/en-us/sections/38524587224347-Get-started
- group: operate
  title: ''
  type: Support
  url: https://loomly.zendesk.com/hc/en-us/requests/new
- group: company
  title: ''
  type: Blog
  url: https://www.loomly.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.loomly.com/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Loomly
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/loomly
- group: other
  title: ''
  type: X
  url: https://x.com/LoomlySocial
- group: commercial
  title: ''
  type: Pricing
  url: https://www.loomly.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.loomly.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.loomly.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.loomly.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.loomly.com
- group: design
  href: https://artifacts.apis.io/loomly/lifecycle/loomly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/loomly-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/loomly/changelog/loomly-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/loomly-changelog.yml
- group: auth
  href: https://artifacts.apis.io/loomly/authentication/loomly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loomly-authentication.yml
- group: design
  href: https://artifacts.apis.io/loomly/conventions/loomly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/loomly-conventions.yml
- group: build
  href: https://artifacts.apis.io/loomly/integrations/loomly-zapier.yml
  title: ''
  type: Integrations
  url: integrations/loomly-zapier.yml
- group: auth
  href: https://artifacts.apis.io/loomly/security/loomly-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/loomly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/loomly/security/loomly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/loomly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/loomly/security/loomly-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/loomly-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/loomly/security/loomly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loomly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/loomly/conformance/loomly-conformance.yml
  title: ''
  type: Compliance
  url: conformance/loomly-conformance.yml
- group: design
  href: https://artifacts.apis.io/loomly/conformance/loomly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loomly-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/loomly/plans/loomly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loomly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/loomly/rate-limits/loomly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/loomly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/loomly/finops/loomly-finops.yml
  title: ''
  type: FinOps
  url: finops/loomly-finops.yml
- group: agent
  href: https://artifacts.apis.io/loomly/llms/loomly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loomly-llms.txt
- group: commercial
  href: https://artifacts.apis.io/loomly/terms/loomly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/loomly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/loomly/privacy/loomly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/loomly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/loomly/eligibility/loomly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/loomly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/loomly/ai-preferences/loomly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/loomly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/loomly/data-license/loomly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/loomly-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Loomly runs no developer site and publishes no API reference or spec — its entire programmable surface (12 triggers, 2 write actions) is listed only on zapier.com, entered through an OAuth authorization endpoint at app.loomly.com/oauth/authorize that 302s to sign-in, and the api.loomly.com host a previous pass recorded does not resolve at all.
  evidence:
  - status: 404
    url: https://www.loomly.com/developers
  - status: 302
    url: https://app.loomly.com/oauth/authorize
  - status: 200
    url: https://zapier.com/apps/loomly/integrations
  - status: 404
    url: https://www.loomly.com/openapi.json
  reason: marketplace-only
  state: gated
created: '2026-06-13'
description: Loomly is a social media management and brand success platform for planning, creating, approving, scheduling and publishing content across Facebook, Instagram, LinkedIn, TikTok, YouTube, Pinterest, Snapchat, Threads, Bluesky and Google Business Profile, with collaboration and approval workflows, a content library, analytics and a community-management inbox. Loomly publishes no public developer API, API reference or machine-readable specification. Its only programmable surfaces are a partner-gated platform API reached through the Loomly Zapier app (12 triggers, 2 actions) over an OAuth 2.0 authorization flow at app.loomly.com, and a public read-only status API on status.loomly.com operated by SorryApp. Loomly was acquired by Bending Spoons on 2 January 2025.
finops:
- has_sources: true
  method: derived
  name: Loomly Finops
  primary_unit: month, billed monthly
  service_category: ''
  slug: loomly-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/loomly.png
layout: provider
modified: '2026-08-13'
name: Loomly
nav: Providers
network: true
overview: 'Loomly is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Content Calendar, Scheduling, Approval Workflows, and Analytics.


  Loomly''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, changelog, and 27 more developer resources.'
plans:
- name: Loomly Plans Pricing
  plan_count: 5
  slug: loomly-plans-pricing
- name: Loomly Price Estimates
  plan_count: 0
  slug: loomly-price-estimates
random_paper: 28
rate_limits:
- limit_count: 1
  name: Loomly Rate Limits
  slug: loomly-rate-limits
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 42.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.22
  coverage:
    artifact_dirs: 27
    catalog_earned: 55.0
    catalog_earned_first_party: 20.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 61.9
  previous_composite: 46.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loomly/loomly-2026-06-20T184715.png
security:
- kind: authentication
  name: Loomly Authentication
  slug: loomly-authentication
  summary_line: oauth2/none · 0 schemes
- kind: domain-security
  name: Loomly Domain Security
  slug: loomly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Loomly Vulnerability Disclosure
  slug: loomly-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Loomly Trust Center
  slug: loomly-trust-center
  summary_line: trust center published
slug: loomly
tags:
- Social Media
- Content Calendar
- Scheduling
- Approval Workflows
- Analytics
- Brand Management
- Publishing
- Community Management
- Marketing
- Social Media Management
website: https://www.loomly.com
---
