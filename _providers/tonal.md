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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://tonal.com/blogs/all.atom
- group: company
  title: ''
  type: Website
  url: https://tonal.com/
- group: company
  title: ''
  type: Blog
  url: https://tonal.com/blogs/all
- group: operate
  title: ''
  type: Support
  url: https://knowledge.tonal.com/s/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TonalFitness
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tonal.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tonal.com/pages/tonal-legal-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tonal.com/pages/tonal-privacy-policies
- group: commercial
  title: ''
  type: Pricing
  url: https://tonal.com/pages/membership
- group: start
  title: ''
  type: Login
  url: https://tonal.com/account
- group: company
  title: ''
  type: Careers
  url: https://tonal.com/pages/careers
- group: operate
  title: ''
  type: Contact
  url: https://tonal.com/pages/contact
- group: agent
  href: https://artifacts.apis.io/tonal/mcp/tonal-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tonal-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tonal/llms/tonal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tonal-llms.txt
- group: agent
  href: https://artifacts.apis.io/tonal/well-known/tonal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tonal-well-known.yml
- group: design
  href: https://artifacts.apis.io/tonal/conformance/tonal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tonal-conformance.yml
- group: design
  href: https://artifacts.apis.io/tonal/lifecycle/tonal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tonal-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/tonal/security/tonal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tonal-domain-security.yml
created: '2026-07-17'
description: 'Tonal is a connected fitness company founded in 2013 by Aly Orady and headquartered in San Francisco, best known for its wall-mounted smart home gym that uses digital weight (electromagnetic resistance) and AI-powered coaching to deliver personalized strength training. The Tonal 2 hardware pairs with a subscription membership offering adaptive weight adjustment, science-backed workout programs, live and on-demand classes, and progress tracking. Tonal publishes no first-party developer API, but its Shopify-hosted storefront exposes an agent-commerce surface: an llms.txt, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, and an MCP endpoint for agent-driven shopping.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tonal.png
layout: provider
mcp_servers:
- description: Remote MCP server at tonal.com over HTTP; 5 tools listed.
  name: Tonal MCP Server
  slug: tonal-storefront-ucp
modified: '2026-10-06'
name: Tonal
nav: Providers
network: true
overview: 'Tonal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Wellness, Fitness, Strength Training, and Connected Fitness.


  Tonal''s developer surface includes engineering blog, support, pricing, and 15 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    base: 16.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.3
  provenance:
    conformance: derived
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tonal/tonal-2026-09-02T163900.png
security:
- kind: domain-security
  name: Tonal Domain Security
  slug: tonal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tonal
tags:
- Company
- Health Wellness
- Fitness
- Strength Training
- Connected Fitness
- Home Gym
- Coaching
- Wellness
website: https://tonal.com/
---
