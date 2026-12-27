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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Intersection's AI-powered Order Management System for out-of-home advertising. Announced 2026-05-11, it is a single API over Intersection's digital screen inventory (LinkNYC and other street, transit,
  name: Intersection Order Management System (OMS) API
  slug: intersection-order-management-system-oms-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.intersection.com/
- group: company
  title: ''
  type: Blog
  url: https://www.intersection.com/insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.intersection.com/insights/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.intersection.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.intersection.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intersection.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Intersection
- group: company
  title: ''
  type: Press
  url: https://www.intersection.com/press/
- group: company
  title: ''
  type: Careers
  url: https://www.intersection.com/join-our-team/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/10016248
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/intersection_co
- group: build
  href: https://artifacts.apis.io/intersection/packages/intersection-packages.yml
  title: ''
  type: Packages
  url: packages/intersection-packages.yml
- group: agent
  href: https://artifacts.apis.io/intersection/llms/intersection-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intersection-llms.txt
- group: auth
  href: https://artifacts.apis.io/intersection/security/intersection-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intersection-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/intersection/plans/intersection-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intersection-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/intersection/rate-limits/intersection-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/intersection-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/intersection/terms/intersection-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/intersection-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/intersection/privacy/intersection-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/intersection-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/intersection/eligibility/intersection-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/intersection-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/intersection/data-license/intersection-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/intersection-data-license.yml
coverage:
  checked: '2026-08-23'
  detail: Intersection's only API - the AI-powered OOH Order Management System it announced on 2026-05-11 as an MCP server built on IAB Tech Lab OpenDirect 2.0 - is published as a press release with no endpoint, no reference and no spec, ending in "contact Intersection directly for access and integration", and every candidate API host either NXDOMAINs or (ixn.intersection.com) resolves to twelve EC2 addresses that accept no connection.
  evidence:
  - status: 200
    url: https://www.intersection.com/announcement/intersection-opens-extensive-street-level-ooh-network-to-ai-agents-for-planning-and-booking/
  - status: 404
    url: https://www.intersection.com/openapi.json
  - status: 404
    url: https://www.intersection.com/.well-known/agent-card.json
  - status: 200
    url: https://registry.modelcontextprotocol.io/v0/servers?search=intersection
  - status: 0
    url: https://ixn.intersection.com/
  reason: sales-gate
  state: gated
created: '2026-08-23'
description: 'Intersection is a New York-based, experience-driven out-of-home (OOH) media and technology company formed from the merger of Titan, a municipal out-of-home advertising operator, and Control Group, a technology and design studio. It operates street-level, transit, airport, bikeshare and place-based advertising networks across 13 major U.S. markets - including LinkNYC, the largest street-level digital network in New York City - and it builds the software behind them: the IxNConnect display-management and communications platform used by cities, transit agencies and airports, and an AI-powered Order Management System (OMS) that exposes inventory discovery, availability, pricing and campaign reservation to AI agents through an MCP server built on the IAB Tech Lab OpenDirect 2.0 specification.'
image: https://www.intersection.com/wp-content/themes/intersection/dist/images/favicons/apple-touch-icon.png
layout: provider
mcp_servers:
- description: On 2026-05-11 Intersection announced that its AI-powered Order Management System (OMS) for out-of-home advertising is reachable by AI agents through an MCP (Model Context Protocol) server, naming Clau
  name: Intersection Order Management System (OMS) MCP Server
  slug: intersection-order-management-system-oms-mcp-server
modified: '2026-08-23'
name: Intersection
nav: Providers
network: true
overview: 'Intersection is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Out-of-Home, Digital Signage, Media, and Smart Cities.


  Intersection''s developer surface includes engineering blog, support, and 18 more developer resources.'
plans:
- name: Intersection Plans Pricing
  plan_count: 0
  slug: intersection-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Intersection Rate Limits
  slug: intersection-rate-limits
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.04
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intersection/intersection-2026-09-02T145908.png
security:
- kind: domain-security
  name: Intersection Domain Security
  slug: intersection-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: intersection
tags:
- Advertising
- Out-of-Home
- Digital Signage
- Media
- Smart Cities
- Transit
- Programmatic
- Agents
- MCP
website: https://www.intersection.com/
---
