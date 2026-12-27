---
access_model:
  confidence: medium
  label: Gated
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://api.tvscientific.app/v1/
  - https://www.tvscientific.com/ctv-demo
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The REST API behind the tvScientific Campaign Management UI, named by tvScientific's own status page as the "Campaign Management API" component running at api.tvscientific.app. Two major versions serv
  name: tvScientific Campaign Management API
  slug: tvscientific-campaign-management-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/tvscientific/rate-limits/tvscientific-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tvscientific-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.tvscientific.com/insight/rss.xml
- group: company
  title: ''
  type: Website
  url: https://tvscientific.com
- group: company
  title: ''
  type: Blog
  url: https://www.tvscientific.com/insight
- group: start
  title: tvScientific Academy
  type: GettingStarted
  url: https://www.tvscientific.com/academy
- group: operate
  title: Contact
  type: Support
  url: https://www.tvscientific.com/contact
- group: operate
  title: Help center (customer login required)
  type: HelpCenter
  url: https://help.tvscientific.com/
- group: start
  title: Campaign Management UI
  type: Login
  url: https://tvscientific.app
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tvScientific
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tvscientific.com/
- group: design
  href: https://artifacts.apis.io/tvscientific/lifecycle/tvscientific-lifecycle.yml
  title: Lifecycle, versioning and status
  type: Lifecycle
  url: lifecycle/tvscientific-lifecycle.yml
- group: build
  title: Partner and measurement integrations
  type: Integrations
  url: https://www.tvscientific.com/integrations
- group: design
  href: https://artifacts.apis.io/tvscientific/components/tvscientific-components.yml
  title: Universal Site Pixel
  type: Components
  url: components/tvscientific-components.yml
- group: build
  href: https://artifacts.apis.io/tvscientific/packages/tvscientific-packages.yml
  title: ''
  type: Packages
  url: packages/tvscientific-packages.yml
- group: commercial
  href: https://artifacts.apis.io/tvscientific/plans/tvscientific-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tvscientific-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tvscientific/llms/tvscientific-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tvscientific-llms.txt
- group: commercial
  title: Platform Master Agreement
  type: TermsOfService
  url: https://www.tvscientific.com/platform-master-agreement-demand
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tvscientific.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.tvscientific.com/
- group: auth
  href: https://artifacts.apis.io/tvscientific/security/tvscientific-trust-center.yml
  title: Trust Center artifact
  type: TrustCenter
  url: security/tvscientific-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tvscientific/security/tvscientific-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tvscientific-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tvscientific/terms/tvscientific-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tvscientific-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tvscientific/privacy/tvscientific-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tvscientific-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tvscientific/compliance/tvscientific-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tvscientific-compliance.yml
- group: other
  href: https://artifacts.apis.io/tvscientific/eligibility/tvscientific-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tvscientific-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tvscientific/data-license/tvscientific-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tvscientific-data-license.yml
created: '2026-07-17'
description: 'tvScientific is a connected-TV (CTV) advertising platform for performance marketers, pairing premium streaming-TV inventory with AI-powered bidding and optimization and outcome-based measurement so brands can run television campaigns against measurable goals like sales, app installs, and site traffic. It positions itself on "premium inventory, AI-powered optimization, and radical transparency," and offers a self-serve buying platform plus an academy and reporting resources for advertisers and agencies. Originally surfaced as a portfolio company of Norwest Venture Partners, it now brands itself "tvScientific by Pinterest" after Pinterest completed its acquisition of the company in February 2026. tvScientific runs a real Campaign Management REST API at api.tvscientific.app — named as a component on its own status page — whose v1 and v2 version roots publicly enumerate 50 resource collections covering campaigns, line items, creatives, audiences, targeting, bid strategies, billing
  and accounts. It publishes no developer program around it: no portal, no API reference, no OpenAPI or GraphQL contract, no SDK, no CLI, and no MCP or agent surface. Every collection but one is credentialed, both documentation hosts sit behind a customer login, and the machine-readable operational signal is limited to an Atlassian Statuspage API and a first-party Google Tag Manager measurement pixel.'
image: https://www.tvscientific.com/hubfs/Opengraph.jpg
layout: provider
modified: '2026-10-06'
name: Tvscientific
nav: Providers
network: true
overview: 'Tvscientific is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Connected TV, CTV, and Streaming.


  Tvscientific''s developer surface includes engineering blog, getting-started guide, support, and 23 more developer resources.'
plans:
- name: Tvscientific Plans Pricing
  plan_count: 0
  slug: tvscientific-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Tvscientific Rate Limits
  slug: tvscientific-rate-limits
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 25.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.05
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 25.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/tvscientific/tvscientific-2026-09-02T164602.png
security:
- kind: authentication
  name: Tvscientific Authentication
  slug: tvscientific-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Tvscientific Domain Security
  slug: tvscientific-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tvscientific Trust Center
  slug: tvscientific-trust-center
  summary_line: trust center published
slug: tvscientific
tags:
- Company
- Advertising
- Connected TV
- CTV
- Streaming
- Performance Marketing
- AdTech
- Measurements
- Campaign Management
- Real-Time Bidding
- Attribution
website: https://tvscientific.com
---
