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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The authenticated REST API behind the Ecorobotix cloud portal at portal.ecorobotix.cloud, which customers use to manage ARA sprayer fleets, treatment jobs and field data. The service is a Django REST '
  name: Ecorobotix Portal API
  slug: ecorobotix-portal-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/ecorobotix/mcp/ecorobotix-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ecorobotix-mcp.yml
- group: other
  href: https://artifacts.apis.io/ecorobotix/hosts/ecorobotix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ecorobotix-hosts.yml
- group: other
  href: https://artifacts.apis.io/ecorobotix/vendors/ecorobotix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ecorobotix-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://ecorobotix.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://ecorobotix.com/company/team/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.ecorobotix.com/en/ara/user-manual/595_s-ts4-2/getting-started-with-the-tablet
- group: docs
  title: ''
  type: Documentation
  url: https://help.ecorobotix.com/
- group: auth
  href: https://artifacts.apis.io/ecorobotix/security/ecorobotix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecorobotix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ecorobotix.com/en-us/
- group: company
  title: ''
  type: Blog
  url: https://press.ecorobotix.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://press.ecorobotix.com/rss
- group: operate
  title: ''
  type: Support
  url: https://ecorobotix.com/en-us/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ecorobotix.com/wp-content/uploads/2025/09/2025-09-01-Ecorobotix_General_Privacy_Policy_ENG-2.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ecorobotix.com/wp-content/uploads/2025/09/2025-09-01-Ecorobotix_End-User-Agreement_ENG.pdf
- group: start
  title: ''
  type: Login
  url: https://portal.ecorobotix.cloud/auth/login/
- group: agent
  href: https://artifacts.apis.io/ecorobotix/llms/ecorobotix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ecorobotix-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ecorobotix/plans/ecorobotix-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ecorobotix-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ecorobotix/rate-limits/ecorobotix-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ecorobotix-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ecorobotix/terms/ecorobotix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ecorobotix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ecorobotix/privacy/ecorobotix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ecorobotix-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/ecorobotix/data-license/ecorobotix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ecorobotix-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: Ecorobotix's API requires authentication and redirects unauthenticated requests, so no public spec is available.
  evidence:
  - status: 401
    url: https://portal.ecorobotix.cloud/api/schema/
  - status: 401
    url: https://portal.ecorobotix.cloud/api/schema/swagger-ui/
  - status: 302
    url: https://portal.ecorobotix.cloud/api/
  reason: customer-only-docs
  state: gated
created: '2026-08-12'
description: Ecorobotix SA is a Swiss agricultural technology company founded in 2011 and headquartered in Yverdon-les-Bains, Switzerland, building AI-driven ultra-high-precision (UHP) crop-care equipment. Its flagship ARA smart sprayer combines Plant-by-Plant AI detection with UHP-Spray-Technology to scan a field, classify crops versus weeds in under 250 milliseconds, and place treatment on a roughly six-by-six centimetre target, cutting herbicide and plant-protection input volumes by up to 95 percent compared with broadcast spraying. The product family spans the ARA620 and ARA595 UHP sprayers for row and vegetable crops, the ALBA UHP sprayer for turf, and a library of crop-specific algorithms for broccoli, carrots, onions and chicory. More than 1,000 ARA units have been deployed across Europe, the United Kingdom, North America, South America and Australia/New Zealand. Machine telemetry, treatment maps and fleet data are delivered to customers through the Ecorobotix cloud portal, which
  is backed by an authenticated REST API; that API is not offered as a public developer program.
image: https://ecorobotix.com/wp-content/uploads/2025/03/favicon-96x96-1.png
layout: provider
mcp_servers:
- description: Remote MCP server at ecorobotix.com over HTTP.
  name: Ecorobotix MCP Server
  slug: ecorobotix
modified: '2026-08-12'
name: Ecorobotix
nav: Providers
network: true
overview: 'Ecorobotix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Precision Agriculture, and Robotics.


  Ecorobotix''s developer surface includes getting-started guide, documentation, engineering blog, support, and 17 more developer resources.'
plans:
- name: Ecorobotix Plans Pricing
  plan_count: 0
  slug: ecorobotix-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Ecorobotix Rate Limits
  slug: ecorobotix-rate-limits
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 21.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.16
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 78.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 20.2
  provenance:
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ecorobotix/ecorobotix-2026-09-02T145326.png
security:
- kind: authentication
  name: Ecorobotix Authentication
  slug: ecorobotix-authentication
  summary_line: session/unknown · 0 schemes
- kind: domain-security
  name: Ecorobotix Domain Security
  slug: ecorobotix-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: ecorobotix
tags:
- Company
- Agriculture
- AgTech
- Precision Agriculture
- Robotics
- Artificial Intelligence
- Computer Vision
- Machine Learning
- Sustainability
- Farm Equipment
- Switzerland
- IoT
website: https://ecorobotix.com/en-us/
---
