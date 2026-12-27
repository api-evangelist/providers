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
    mcp_server: documented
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Predictive price-assurance API that optimizes fares across EDIFACT, NDC, GDS, aggregators, and low-cost carriers, applying margin protection at both the search and post-booking stages.
  name: Wenrix FareSight API
  slug: wenrix-faresight-api
- description: Flight-flexibility API delivering short- and long-term flexibility options, refund guarantees, and price-lock capabilities through a single unified integration.
  name: Wenrix FlexEngine API
  slug: wenrix-flexengine-api
- description: Post-booking servicing automation API that automates cancellations, refunds, and changes at 93%+ automation across all content sources, with a conversational servicing layer available as either a REST
  name: Wenrix DeepFlow API
  slug: wenrix-deepflow-api
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.wenrix.com/feed/
- group: auth
  href: https://artifacts.apis.io/wenrix/security/wenrix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wenrix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wenrix.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.wenrix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wenrix.com/
- group: company
  title: ''
  type: Blog
  url: https://www.wenrix.com/blog/
- group: company
  title: ''
  type: About
  url: https://www.wenrix.com/about-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wenrix.com/tcs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wenrix.com/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://docs.wenrix.com/
- group: agent
  href: https://artifacts.apis.io/wenrix/mcp/wenrix-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wenrix-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/wenrix/terms/wenrix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wenrix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wenrix/privacy/wenrix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wenrix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wenrix/eligibility/wenrix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wenrix-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wenrix/data-license/wenrix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wenrix-data-license.yml
created: '2026-07-17'
description: 'Wenrix is an AI infrastructure company for the travel industry, providing embedded AI that helps Online Travel Agencies (OTAs) and Travel Management Companies (TMCs) drive revenue and operational efficiency from search through post-trip servicing. Founded in 2017 and backed by Insight Partners, Wenrix processes roughly $12 billion in annual air volume across 60+ global OTAs and TMCs. Its platform is delivered as three API-first products: FareSight, a predictive price-assurance engine that optimizes pricing across EDIFACT, NDC, GDS, aggregators, and low-cost carriers at both search and post-booking stages; FlexEngine, a flight-flexibility solution offering short- and long-term flexibility, refund guarantees, and price-lock through a single API; and DeepFlow, a post-booking servicing automation layer that automates cancellations, refunds, and changes at 93%+ automation rates and is available as either an API or an MCP (Model Context Protocol) Server. Wenrix operates from offices
  in Tel Aviv, New York, and Barcelona.'
image: https://www.wenrix.com/wp-content/themes/wenrixTheme/assets/img/logo.png
layout: provider
mcp_servers:
- description: ''
  name: Wenrix MCP Server
  slug: wenrix-deepflow
modified: '2026-10-06'
name: Wenrix
nav: Providers
network: true
overview: 'Wenrix is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Airlines, Booking, and Artificial Intelligence.


  Wenrix''s developer surface includes documentation, engineering blog, signup flow, and 12 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 16.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 35.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 70.0
    operational_transparency: 0.0
  previous_composite: 15.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wenrix/wenrix-2026-09-02T170617.png
security:
- kind: domain-security
  name: Wenrix Domain Security
  slug: wenrix-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: wenrix
tags:
- Company
- Travel
- Airlines
- Booking
- Artificial Intelligence
- Automation
- Pricing
- MCP
website: https://www.wenrix.com/
---
