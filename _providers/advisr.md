---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
- description: The Advisr REST API exposes the objects inside the Advisr Platform — company, groups, clients, agencies, campaigns (including product summary and detail, product recommendations, geo, audience, presen
  name: Advisr API
  slug: advisr-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/advisr/rate-limits/advisr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/advisr-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/advisr/security/advisr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/advisr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.advisr.com/
- group: company
  title: ''
  type: Blog
  url: https://www.advisr.com/resources
- group: operate
  title: ''
  type: Support
  url: https://support.advisr.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.advisr.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.advisr.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.advisr.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/advisr-io
- group: build
  href: https://artifacts.apis.io/advisr/packages/advisr-packages.yml
  title: ''
  type: Packages
  url: packages/advisr-packages.yml
- group: commercial
  href: https://artifacts.apis.io/advisr/plans/advisr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/advisr-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/advisr/llms/advisr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/advisr-llms.txt
- group: agent
  href: https://artifacts.apis.io/advisr/mcp/advisr-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/advisr-mcp.yml
created: '2026-09-09'
description: Advisr is a New York-based sales operating system built for the media and advertising industry. Its platform helps broadcast, publishing, cable and agency sales teams plan campaigns, match products to advertiser goals and budgets, dynamically generate client-ready proposals and presentations, automate collaboration and approval workflows, and forecast revenue from real-time dashboards. Advisr publishes a public, read-oriented REST API at https://api.advisr.com/v1 covering companies, groups, clients, agencies, campaigns, products, users, industries and categories, goals, files, bulk exports and custom fields, documented as a static HTML reference at https://apidocs.advisr.com. Access tokens are issued by Advisr support rather than self-service.
image: https://cdn.prod.website-files.com/63e3bd34df9e1947a4fd9a7a/63e99a7ce0068292ab161dba_advisr-icon.png
layout: provider
modified: '2026-09-09'
name: Advisr
nav: Providers
network: true
overview: 'Advisr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Media, Sales, and Sales Enablement.


  Advisr''s developer surface includes engineering blog, support, and 11 more developer resources.'
plans:
- name: Advisr Plans Pricing
  plan_count: 0
  slug: advisr-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Advisr Rate Limits
  slug: advisr-rate-limits
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 18.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.57
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/advisr/advisr-2026-10-11T092904.png
security:
- kind: authentication
  name: Advisr Authentication
  slug: advisr-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Advisr Domain Security
  slug: advisr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: advisr
tags:
- Company
- Advertising
- Media
- Sales
- Sales Enablement
- Media Planning
- Proposals
- Advertising Sales
- Campaigns
- CRM
website: https://www.advisr.com/
---
