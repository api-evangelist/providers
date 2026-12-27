---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/bizible-marketing-analytics/security/bizible-marketing-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bizible-marketing-analytics-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://experienceleague.adobe.com/en/docs/marketo-measure/using/home
- group: company
  title: ''
  type: Website
  url: https://bizible.com/
- group: build
  href: https://artifacts.apis.io/bizible-marketing-analytics/packages/bizible-marketing-analytics-packages.yml
  title: ''
  type: Packages
  url: packages/bizible-marketing-analytics-packages.yml
- group: design
  href: https://artifacts.apis.io/bizible-marketing-analytics/components/bizible-marketing-analytics-components.yml
  title: ''
  type: Components
  url: components/bizible-marketing-analytics-components.yml
- group: operate
  href: https://artifacts.apis.io/bizible-marketing-analytics/changelog/bizible-marketing-analytics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bizible-marketing-analytics-changelog.yml
- group: design
  href: https://artifacts.apis.io/bizible-marketing-analytics/lifecycle/bizible-marketing-analytics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bizible-marketing-analytics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bizible-marketing-analytics/conformance/bizible-marketing-analytics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bizible-marketing-analytics-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/bizible-marketing-analytics/plans/bizible-marketing-analytics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bizible-marketing-analytics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bizible-marketing-analytics/rate-limits/bizible-marketing-analytics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bizible-marketing-analytics-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/bizible-marketing-analytics/llms/bizible-marketing-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bizible-marketing-analytics-llms.txt
coverage:
  checked: '2026-08-13'
  detail: The Bizible brand is fully absorbed into Adobe — bizible.com and www.bizible.com answer HTTP 301 on every path (including /robots.txt and every /.well-known/ path) and redirect to Adobe's Marketo Measure product page, leaving only an Akamai CDN serving the bizible.js tracking tag as a live first-party surface; no api./developers./docs.bizible.com subdomain resolves at all.
  evidence:
  - status: 301
    url: https://bizible.com/.well-known/agent-card.json
  - status: 301
    url: https://bizible.com/openapi.json
  - status: 0
    url: https://api.bizible.com/
  - status: 200
    url: https://cdn.bizible.com/scripts/bizible.js
  reason: defunct
  state: none
created: '2026-07-17'
description: Bizible was a B2B marketing attribution and revenue analytics platform that connected marketing activity to pipeline and revenue across advertising, web, CRM, and marketing-automation channels. Acquired by Marketo in 2018 and subsequently by Adobe, the product now ships as Adobe Marketo Measure (formerly Bizible); the bizible.com domain 301-redirects to Adobe and its product documentation has moved to the Adobe Experience League. It has no standalone public developer portal, OpenAPI, or API reference of its own — integration is handled through Adobe/Marketo Measure and CRM connectors.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bizible-marketing-analytics.png
layout: provider
modified: '2026-08-13'
name: Bizible Marketing Analytics
nav: Providers
network: true
overview: 'Bizible Marketing Analytics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Analytics, Marketing Attribution, and Revenue Analytics.


  Bizible Marketing Analytics'' developer surface includes documentation, changelog, and 9 more developer resources.'
plans:
- name: Bizible Marketing Analytics Plans Pricing
  plan_count: 0
  slug: bizible-marketing-analytics-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Bizible Marketing Analytics Rate Limits
  slug: bizible-marketing-analytics-rate-limits
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 11.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.21
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 10.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bizible-marketing-analytics/bizible-marketing-analytics-2026-07-25T203222.png
security:
- kind: domain-security
  name: Bizible Marketing Analytics Domain Security
  slug: bizible-marketing-analytics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bizible-marketing-analytics
tags:
- Company
- Marketing
- Analytics
- Marketing Attribution
- Revenue Analytics
- B2B
- Adobe
- Marketo
- Attribution
website: https://bizible.com/
---
