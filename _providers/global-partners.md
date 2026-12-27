---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 16.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The public WordPress REST API (wp-json) of the Global Partners LP website at www.globalp.com: the route index of the site''s content management system, catalogued as one site surface rather than as sep'
  name: Global Partners LP Website (WordPress REST)
  slug: globalp-com-website-wordpress-rest
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/global-partners/authentication/global-partners-authentication.yml
  title: ''
  type: Authentication
  url: authentication/global-partners-authentication.yml
- group: auth
  href: https://artifacts.apis.io/global-partners/security/global-partners-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/global-partners-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/global-companies-llc
- group: company
  title: ''
  type: Website
  url: https://www.globalp.com
- group: company
  title: ''
  type: Blog
  url: https://www.globalp.com/feed
- group: start
  title: ''
  type: Customer Portal
  url: https://www.globalp.com/what-we-offer/globalconnect-portal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.globalp.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.globalp.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.globalp.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://connect.globalp.com/Login/Login
- group: agent
  href: https://artifacts.apis.io/global-partners/well-known/global-partners-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/global-partners-well-known.yml
- group: agent
  href: https://artifacts.apis.io/global-partners/mcp/global-partners-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/global-partners-mcp.yml
- group: agent
  href: https://artifacts.apis.io/global-partners/llms/global-partners-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/global-partners-llms.txt
- group: design
  href: https://artifacts.apis.io/global-partners/conformance/global-partners-conformance.yml
  title: ''
  type: Conformance
  url: conformance/global-partners-conformance.yml
- group: design
  href: https://artifacts.apis.io/global-partners/errors/global-partners-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/global-partners-problem-types.yml
- group: design
  href: https://artifacts.apis.io/global-partners/lifecycle/global-partners-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/global-partners-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/global-partners/conventions/global-partners-conventions.yml
  title: ''
  type: Conventions
  url: conventions/global-partners-conventions.yml
- group: design
  href: https://artifacts.apis.io/global-partners/data-model/global-partners-data-model.yml
  title: ''
  type: DataModel
  url: data-model/global-partners-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/global-partners/plans/global-partners-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/global-partners-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/global-partners/rate-limits/global-partners-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/global-partners-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/global-partners/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/global-partners/terms/global-partners-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/global-partners-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/global-partners/privacy/global-partners-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/global-partners-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/global-partners/eligibility/global-partners-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/global-partners-eligibility.yml
created: '2026-03-21'
description: 'Global Partners LP is a leading independent owner, supplier, and operator of liquid energy terminals, fueling locations, and retail experiences. The company distributes gasoline, distillates, residual oil, renewable fuels, crude oil, and propane across the Northeast United States through an integrated network of terminals, gas stations, and convenience stores. Global Partners publishes no developer program, no API keys and no API documentation, but www.globalp.com runs on WordPress and serves a fully public, unauthenticated WordPress REST API whose custom content types model the company itself: 157 terminals (sw_terminal), 846 retail locations (sw_retail_location), real-estate listings, leadership profiles, and the product, service, fuel-type, fuel-brand, retail-brand, state, supply-method and ownership-status taxonomies applied to them.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/global-partners.png
layout: provider
modified: '2026-09-12'
name: Global Partners LP
nav: Providers
network: true
overview: 'Global Partners LP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Fuel Distribution, Oil and Gas, Petroleum, and Retail Fuel.


  Global Partners LP''s developer surface includes authentication, engineering blog, support, and 21 more developer resources.'
plans:
- name: Global Partners LP Plans Pricing
  plan_count: 0
  slug: global-partners-plans-pricing
press:
- date: ''
  title: NVIDIA Releases New Physical AI Models as Global ...
  url: https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Releases-New-Physical-AI-Models-as-Global-Partners-Unveil-Next-Generation-Robots/default.aspx
- date: ''
  title: Global Partners Recognized for Second Consecutive Year on Boston Globe’s Fastest-Growing Companies List
  url: https://www.globalp.com/who-we-are/news-media/global-partners-recognized-for-second-consecutive-year-on-boston-globes-fastest-growing-companies-list
- date: ''
  title: Global Partners Declares First-Quarter 2026 Cash Distribution of $0.7650  on Common Units
  url: https://www.globalp.com/who-we-are/news-media/global-partners-declares-first-quarter-2026-cash-distribution-of-0-7650-on-common-units
- date: ''
  title: S&P Global Partners with Eightfold AI on Innovative Talent ...
  url: https://www.prnewswire.com/news-releases/sp-global-partners-with-eightfold-ai-on-innovative-talent-intelligence-platform-advancing-capabilities-of-companys-future-ready-workforce-302592772.html
- date: ''
  title: Alltown Fresh® Launches “Tacos That Give Back” Campaign in Honor of Military Appreciation Month
  url: https://www.globalp.com/who-we-are/news-media/alltown-fresh-launches-tacos-that-give-back-campaign-in-honor-of-military-appreciation-month
- date: ''
  title: Global Infrastructure Partners, BlackRock, Microsoft, and ...
  url: https://www.global-infra.com/news/global-infrastructure-partners-blackrock-microsoft-and-mgx-launch-new-ai-partnership-to-invest-in-data-centers-and-supporting-power-infrastructure/
- date: ''
  title: Alltown Fresh® Brings Chef-Crafted Kitchen and Marketplace Experience to Framingham
  url: https://www.globalp.com/who-we-are/news-media/alltown-fresh-brings-chef-crafted-kitchen-and-marketplace-experience-to-framingham
- date: ''
  title: Global Partners Completes First EV Charging Station in Maine New DC Fast Charging site in Orono expands clean-energy access and supports Maine’s climate goals
  url: https://www.globalp.com/who-we-are/news-media/global-partners-completes-first-ev-charging-station-in-maine-new-dc-fast-charging-site-in-orono-expands-clean-energy-access-and-supports-maines-climate-goals
random_paper: 29
rate_limits:
- limit_count: 0
  name: Global Partners LP Rate Limits
  slug: global-partners-rate-limits
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 13.2
      score: 17.7
      weight: 0.15
    base: 19.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.53
  coverage:
    artifact_dirs: 25
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 20.5
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/global-partners/global-partners-2026-06-20T181914.png
security:
- kind: authentication
  name: Global Partners LP Authentication
  slug: global-partners-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Global Partners LP Domain Security
  slug: global-partners-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: global-partners-find-retail-locations
  slug: global-partners-find-retail-locations
  url: https://artifacts.apis.io/global-partners/skills/global-partners-find-retail-locations.md
- name: global-partners-find-terminals
  slug: global-partners-find-terminals
  url: https://artifacts.apis.io/global-partners/skills/global-partners-find-terminals.md
- name: global-partners-track-news
  slug: global-partners-track-news
  url: https://artifacts.apis.io/global-partners/skills/global-partners-track-news.md
slug: global-partners
tags:
- Energy
- Fuel Distribution
- Oil and Gas
- Petroleum
- Retail Fuel
- Terminal
- Fortune 500
- WordPress
- Terminal Network
- Retail Locations
website: https://www.globalp.com
---
