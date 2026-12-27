---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only REST API providing programmatic access to the article data behind a Muck Rack Saved Search. Sold as an add-on to Premier-tier subscriptions; authenticated with an organization API key presen
  name: Muck Rack API
  slug: muck-rack-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/muck-rack/rate-limits/muck-rack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/muck-rack-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://muckrack.com/blog/feed.xml
- group: auth
  href: https://artifacts.apis.io/muck-rack/security/muck-rack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/muck-rack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://muckrack.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.muckrack.com/en/articles/10175260-muck-rack-api
- group: commercial
  title: ''
  type: Pricing
  url: https://muckrack.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://muckrack.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.muckrack.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://muckrack.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://muckrack.com/privacy
- group: start
  title: ''
  type: Login
  url: https://muckrack.com/account/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/muckrack
- group: operate
  title: ''
  type: StatusPage
  url: https://status.muckrack.com/
- group: auth
  title: ''
  type: Security
  url: https://muckrack.com/responsible-disclosure
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.muckrack.com/
- group: auth
  href: https://artifacts.apis.io/muck-rack/conformance/muck-rack-conformance.yml
  title: ''
  type: Compliance
  url: conformance/muck-rack-conformance.yml
- group: build
  href: https://artifacts.apis.io/muck-rack/packages/muck-rack-packages.yml
  title: ''
  type: Packages
  url: packages/muck-rack-packages.yml
- group: commercial
  href: https://artifacts.apis.io/muck-rack/plans/muck-rack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/muck-rack-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/muck-rack/security/muck-rack-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/muck-rack-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/muck-rack/llms/muck-rack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/muck-rack-llms.txt
- group: design
  href: https://artifacts.apis.io/muck-rack/data-model/muck-rack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/muck-rack-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/muck-rack/terms/muck-rack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/muck-rack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/muck-rack/eligibility/muck-rack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/muck-rack-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/muck-rack/ai-preferences/muck-rack-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/muck-rack-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/muck-rack/data-license/muck-rack-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/muck-rack-data-license.yml
created: '2026-08-26'
description: Muck Rack is a public relations and earned-media software platform that combines a journalist and media-outlet database, media monitoring across news, print, broadcast, social and generative AI engines, pitching and press-release distribution, and executive-ready earned-media reporting. The Muck Rack API is a paid add-on for Premier-tier customers that provides programmatic access to the article data behind a Saved Search, so communications teams can pipe earned coverage into internal systems such as Snowflake or business-intelligence tools such as Power BI and Tableau. API keys are issued by an account Admin under Organization Settings, and the API reference itself is published only to authenticated customers.
image: https://cdn.muckrack.com/static/images/icon_facebook_share.f9886809.jpg
layout: provider
modified: '2026-10-06'
name: Muck Rack
nav: Providers
network: true
overview: 'Muck Rack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Public Relations, Media Monitoring, Media Database, Journalists, and Communications.


  Muck Rack''s developer surface includes documentation, pricing, engineering blog, support, and 21 more developer resources.'
plans:
- name: Muck Rack Plans Pricing
  plan_count: 3
  slug: muck-rack-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Muck Rack Rate Limits
  slug: muck-rack-rate-limits
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 32.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.94
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 35.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa-cpra
    jurisdictions_satisfied: 2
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
screenshot: https://apis.io/screenshots/muck-rack/muck-rack-2026-09-02T150710.png
security:
- kind: authentication
  name: Muck Rack Authentication
  slug: muck-rack-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Muck Rack Domain Security
  slug: muck-rack-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Muck Rack Vulnerability Disclosure
  slug: muck-rack-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Muck Rack Trust Center
  slug: muck-rack-trust-center
  summary_line: SOC 2 Type II, GDPR, CCPA / CPRA, Cloud Security Alliance CAIQ v4 (under NDA)
slug: muck-rack
tags:
- Public Relations
- Media Monitoring
- Media Database
- Journalists
- Communications
- Press Releases
- Earned Media
- Social Listening
- Marketing
- News
- Analytics
- Company
website: https://muckrack.com/
---
