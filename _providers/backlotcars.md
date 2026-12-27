---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/backlotcars/security/backlotcars-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backlotcars-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://backlotcars.com
- group: start
  title: OPENLANE Connect – dealer integration API
  type: DeveloperPortal
  url: https://info.openlane.eu/en/start-to-sell/openlane-connect/
- group: company
  title: OPENLANE Insights
  type: Blog
  url: https://www.openlane.com/insights/
- group: operate
  title: Contact OPENLANE
  type: Support
  url: https://www.openlane.com/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://app.openlane.com/sign_up?step=0
- group: start
  title: ''
  type: Login
  url: https://app.openlane.com/sign_in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openlane.com/privacy_policy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://raw.githubusercontent.com/api-evangelist/backlotcars/refs/heads/main/llms/backlotcars-llms.txt
created: '2026-07-17'
description: BacklotCars, Inc. is a dealer-to-dealer wholesale used-vehicle marketplace, founded in Kansas City and acquired by KAR Global (now OPENLANE, Inc.), whose technology was consolidated into the OPENLANE US marketplace. It connects thousands of franchise and independent dealers through a 24/7 bid-ask marketplace, "Buy It Now" listings, and timed auctions scheduled throughout each week, backed by native mobile apps, in-lane vehicle inspections with AI-analyzed engine recordings, transportation, and floor-plan financing. Commercial sellers and dealer groups can push inventory straight from their own systems into OPENLANE Sell via OPENLANE Connect, a lightweight dealer integration API with a dedicated test environment. This profile began as a 500 Global portfolio lead surfaced into the API Evangelist network and was enriched from OPENLANE's public marketing and product surface; the platform publishes no public OpenAPI or open developer portal.
image: https://www.openlane.com/wp-content/uploads/2024/07/Featured-Image-OPENLANE.com-final.png
layout: provider
modified: '2026-07-18'
name: Backlotcars
nav: Providers
network: true
overview: 'Backlotcars is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Wholesale, Vehicle Auctions, and Marketplace.


  Backlotcars'' developer surface includes engineering blog, support, signup flow, and 6 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 12.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.24
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/backlotcars/backlotcars-2026-07-25T202228.png
security:
- kind: domain-security
  name: Backlotcars Domain Security
  slug: backlotcars-domain-security
  summary_line: TLSv1.3 · DMARC
slug: backlotcars
tags:
- Company
- Automotive
- Wholesale
- Vehicle Auctions
- Marketplace
- Dealers
- Used Cars
- Remarketing
- Two-Sided Marketplace
website: https://backlotcars.com
---
