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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/panera-bread/security/panera-bread-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/panera-bread-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.panerabread.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cloud.panerabread.com/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.cloud.panerabread.com/authentication
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.cloud.panerabread.com/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/panera-bread
- group: company
  title: ''
  type: Careers
  url: https://www.panerabread.com/en-us/careers/careers.html
- group: operate
  title: ''
  type: ContactUs
  url: https://www.panerabread.com/en-us/contact.html
description: Panera Bread is a chain of bakery-cafe fast casual restaurants offering sandwiches, soups, salads, pasta, and bakery items with a focus on clean food and convenience, anchored by the MyPanera loyalty program. Panera operates a private developer portal at developer.cloud.panerabread.com (built on Google Apigee X) that lists an APIs catalog and an OAuth-based authentication guide, but the API reference and OpenAPI specifications are gated behind authentication and are not publicly accessible. No openly documented, self-service public developer API is available at this time; access appears to be limited to partners and authenticated developers.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/panera-bread.png
layout: provider
modified: '2026-06-03'
name: Panera Bread
nav: Providers
network: true
overview: 'Panera Bread is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Food and Beverage, Bakery, and Fortune 1000.


  Panera Bread''s developer surface includes authentication and 7 more developer resources.'
press:
- date: ''
  title: Panera Tests New AI Technology for Bakery-Cafe Drive- ...
  url: https://www.panerabread.com/en-us/press/press-room/panera-tests-new-ai-technology.html
- date: ''
  title: A Quick Dive into the Current State of Drive-Thru Solutions
  url: https://partech.com/2023/03/14/drive-thru-technology-is-evolving-as-we-know-it-a-quick-dive-into-the-current-state-of-drive-thru-solutions/
- date: ''
  title: Panera Bread News & Media
  url: https://www.kioskmarketplace.com/companies/panera-bread/media/
- date: ''
  title: Panera pilots talking restaurant bot to enhance guest ...
  url: https://www.bakeryandsnacks.com/Article/2022/08/30/Panera-pilots-talking-restaurant-bot-to-enhance-guest-experience-in-drive-thru-bakery-cafes/
- date: ''
  title: Panera tests automated coffee brewing system
  url: https://www.facebook.com/groups/334753240947835/posts/653552035734619/
random_paper: 26
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.84
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/panera-bread/panera-bread-2026-06-20T191337.png
security:
- kind: domain-security
  name: Panera Bread Domain Security
  slug: panera-bread-domain-security
  summary_line: TLSv1.3 · DMARC
slug: panera-bread
tags:
- Restaurant
- Food and Beverage
- Bakery
- Fortune 1000
website: https://www.panerabread.com
---
