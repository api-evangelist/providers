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
  href: https://artifacts.apis.io/fyllo/security/fyllo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fyllo-domain-security.yml
- group: design
  href: https://artifacts.apis.io/fyllo/conformance/fyllo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fyllo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fyllo/llms/fyllo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fyllo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/fyllo/plans/fyllo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fyllo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fyllo/rate-limits/fyllo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fyllo-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.semasio.com/
- group: company
  title: ''
  type: Blog
  url: https://www.semasio.com/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://www.semasio.com/contact/general
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.semasio.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.semasio.com/legal/semasio-privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.semasio.com/company/newsroom
- group: company
  title: ''
  type: About
  url: https://www.semasio.com/company/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/semasio/
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/fyllo_stock/
- group: commercial
  href: https://artifacts.apis.io/fyllo/terms/fyllo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fyllo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fyllo/eligibility/fyllo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fyllo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fyllo/data-license/fyllo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fyllo-data-license.yml
coverage:
  checked: '2026-08-16'
  detail: Semasio's entire 324-page sitemap is marketing, legal, case-study and podcast content with no developer, API or documentation path, and the only non-marketing hosts it operates — the uip.semasio.net platform UI, which serves a disallow-all robots.txt, and an authentik single sign-on at auth.semasio.net — return 404 for every OpenAPI, GraphQL, MCP and agent-card path probed.
  evidence:
  - status: 200
    url: https://www.semasio.com/sitemap.xml
  - status: 404
    url: https://uip.semasio.net/openapi.json
  - status: 404
    url: https://uip.semasio.net/graphql
  - status: 404
    url: https://www.semasio.com/.well-known/agent-card.json
  - status: 404
    url: https://www.semasio.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-16'
description: Semasio is a Hamburg, Germany advertising-technology company whose semantic targeting platform builds audience, contextual and brand-fit segments for brands, agencies and DSPs across roughly 30 languages and 50 countries. Founded in 2010, it was acquired in 2022 by Casters Holdings, Inc. operating under the Fyllo brand; the combined business traded as Fyllo|Semasio, rebranded to Semasio in April 2024, and was acquired by Samba TV on 31 October 2024. Products include Audience Targeting, Audience Extension, Contextual Targeting, ContextualPLUS, Brand Fit, Interactive Screens, HypertailPMP and the Semasio Factory data onboarding and modeling service. Semasio operates a login-only platform (uip.semasio.net) behind an authentik single sign-on host and publishes no public developer program, API reference, SDK or machine-readable specification.
image: https://cdn.prod.website-files.com/65f445b220ec08022f24d171/661d908d87157eb6fe65f1bd_opengraph-global.png
layout: provider
modified: '2026-08-16'
name: Semasio
nav: Providers
network: true
overview: 'Semasio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Marketing, AdTech, and Audience Targeting.


  Semasio''s developer surface includes engineering blog, support, and 15 more developer resources.'
plans:
- name: Semasio Plans Pricing
  plan_count: 0
  slug: fyllo-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Semasio Rate Limits
  slug: fyllo-rate-limits
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 11.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.38
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 11.4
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fyllo/fyllo-2026-09-02T145547.png
security:
- kind: domain-security
  name: Semasio Domain Security
  slug: fyllo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fyllo
tags:
- Company
- Advertising
- Marketing
- AdTech
- Audience Targeting
- Contextual Advertising
- Data
- Segments
- Programmatic
website: https://www.semasio.com/
---
