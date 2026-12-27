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
- group: company
  title: ''
  type: Website
  url: https://foundryco.com/our-solutions/software-q2/
- group: other
  title: ''
  type: Parent
  url: https://foundryco.com
- group: other
  title: ''
  type: Product
  url: https://foundryco.com/our-solutions/account-based-marketing/
- group: other
  title: ''
  type: IntentData
  url: https://foundryco.com/our-solutions/data/intent-data/
- group: other
  title: ''
  type: Advertising
  url: https://foundryco.com/our-solutions/advertising/
- group: other
  title: ''
  type: WebPersonalization
  url: https://foundryco.com/our-solutions/website-visitor-tracking/
- group: other
  title: ''
  type: KnowledgeBase
  url: https://learning.foundryco.com/hc/en-us
- group: operate
  title: ''
  type: Support
  url: https://learning.foundryco.com/hc/en-us
- group: other
  title: ''
  type: HubSpotMarketplace
  url: https://ecosystem.hubspot.com/marketplace/apps/triblio
- group: build
  title: ''
  type: BomboraIntegration
  url: https://bombora.com/integration/triblio/
- group: company
  title: ''
  type: Blog
  url: https://foundryco.com/blog/
- group: company
  title: ''
  type: Press
  url: https://foundryco.com/press/
- group: company
  title: ''
  type: Careers
  url: https://foundryco.com/work-here/
- group: operate
  title: ''
  type: Contact
  url: https://foundryco.com/contact-us/
- group: other
  title: ''
  type: AcquisitionAnnouncement
  url: https://foundryco.com/blog/idg-acquires-triblio-heres-why-it-matters/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foundryco.com/terms-of-service-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foundryco.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://foundryco.com/about-us/privacy-compliance/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/triblio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/triblio
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/triblio
- group: build
  href: https://artifacts.apis.io/triblio/packages/triblio-packages.yml
  title: ''
  type: Packages
  url: packages/triblio-packages.yml
- group: commercial
  href: https://artifacts.apis.io/triblio/plans/triblio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/triblio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/triblio/rate-limits/triblio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/triblio-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/triblio/security/triblio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/triblio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/triblio/llms/triblio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/triblio-llms.txt
coverage:
  checked: '2026-08-12'
  detail: The Triblio brand has been fully absorbed into Foundry and its entire web surface decommissioned — triblio.com is still registered to MarkMonitor and delegated to four Route 53 nameservers, but those nameservers answer REFUSED because the hosted zone was deleted, so the marketing site, the application at app.triblio.com and the knowledge base at learning.triblio.com all fail DNS resolution; the product now ships as "Foundry ABM, powered by Triblio" and Foundry's only developer portal documents the KickFire APIs, a different product, which must not be attributed here.
  evidence:
  - status: 0
    url: https://www.triblio.com
  - status: 0
    url: https://learning.triblio.com/
  - status: 503
    url: https://intent.foundryco.com/login
  - status: 403
    url: https://learning.foundryco.com/hc/en-us
  - status: 200
    url: https://foundryco.com/our-solutions/software-q2/
  - status: 200
    url: https://foundryco.com/developers/
  reason: defunct
  state: none
created: '2026-05-25'
description: 'Triblio is an account-based marketing (ABM) platform now owned by Foundry, the marketing services and data unit of International Data Group (IDG). Originally founded in Reston, Virginia, Triblio was acquired by IDG/Foundry in June 2020 as the cornerstone of a multi-year strategy to combine first- party publisher data, third-party intent signals, and ABM advertising, web personalization, and sales acceleration into a single platform. The product combines account-based advertising, intent-driven audience segmentation, website personalization, and a Smart Score that ranks accounts using behavioral signals from first-party web visits, third-party intent providers (notably Bombora Company Surge and G2 intent), CRM data, and Foundry''s own publisher network. Triblio integrates with major CRMs and marketing automation systems including Salesforce, HubSpot, Microsoft Dynamics 365, SugarCRM, Marketo, Pardot, LinkedIn Campaign Manager, Google Analytics, and Slack. Foundry positions Triblio
  as the engine behind its broader Sales Acceleration and Foundry ABM offerings, with intent data feeds from Bombora ingested weekly and G2 intent ingested nightly. Triblio does not publish a public developer API portal, OpenAPI specification, or open-source SDKs; the GitHub organization at github.com/triblio was archived in January 2026 with no public repos. Customer integrations are delivered through pre-built CRM and MAP connectors, an Apps Marketplace, and platform-internal automation rather than a self-serve developer API. As of a 2026-08-12 probe the Triblio brand has no web surface of its own: triblio.com remains registered to MarkMonitor through 2027 but its Route 53 hosted zone has been deleted, so the marketing site, the app.triblio.com login, and the learning.triblio.com knowledge base all fail DNS resolution. The product now ships as "Foundry ABM, powered by Triblio" at foundryco.com, and the knowledge base has moved to learning.foundryco.com — a Cloudflare-fronted CNAME to triblio.zendesk.com.
  Foundry''s sole developer portal covers the KickFire APIs, a different Foundry product, and is not attributed to Triblio.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/triblio.png
layout: provider
modified: '2026-08-12'
name: Triblio
nav: Providers
network: true
overview: 'Triblio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Account Based Marketing, Advertising, Intent Data, Marketing Technology, and MarTech.


  Triblio''s developer surface includes support, engineering blog, and 24 more developer resources.'
plans:
- name: Triblio Plans Pricing
  plan_count: 0
  slug: triblio-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Triblio Rate Limits
  slug: triblio-rate-limits
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 11.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.58
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 11.6
  provenance: null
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
screenshot: https://apis.io/screenshots/triblio/triblio-2026-06-20T195708.png
security:
- kind: domain-security
  name: Triblio Domain Security
  slug: triblio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: triblio
tags:
- Account Based Marketing
- Advertising
- Intent Data
- Marketing Technology
- MarTech
- B2B Marketing
- Sales Acceleration
- Web Personalization
- Audience Segmentation
- Demand Generation
- CRM Integration
- Foundry
- IDG
website: https://foundryco.com/our-solutions/software-q2/
---
