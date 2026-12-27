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
    agentic_commerce: platform
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Universal Commerce Protocol (UCP) MCP service for the SIBIONICS online store, advertised in the store's own llms.txt and /.well-known/ucp profile, for product discovery (search_catalog, lookup_catalog
  name: SIBIONICS Store Agentic Commerce (UCP MCP)
  slug: sibionics-store-ucp-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/sibionics/rate-limits/sibionics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sibionics-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sibionics/conventions/sibionics-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sibionics-conventions.yml
- group: design
  href: https://artifacts.apis.io/sibionics/conventions/sibionics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sibionics-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sibionics/authentication/sibionics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sibionics-authentication.yml
- group: design
  href: https://artifacts.apis.io/sibionics/lifecycle/sibionics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sibionics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sibionics/conformance/sibionics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sibionics-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sibionics/llms/sibionics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sibionics-llms.txt
- group: agent
  href: https://artifacts.apis.io/sibionics/mcp/sibionics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sibionics-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sibionics/well-known/sibionics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sibionics-well-known.yml
- group: other
  href: https://artifacts.apis.io/sibionics/hosts/sibionics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sibionics-hosts.yml
- group: build
  href: https://artifacts.apis.io/sibionics/integrations/sibionics-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sibionics-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sibionics/vendors/sibionics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sibionics-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.sibionicscgm.com/account/login
- group: company
  title: ''
  type: Website
  url: https://www.sibionicscgm.com/
- group: auth
  href: https://artifacts.apis.io/sibionics/security/sibionics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sibionics-domain-security.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.sibionicscgm.com/pages/get-started
- group: operate
  title: ''
  type: Support
  url: https://www.sibionicscgm.com/pages/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.sibionicscgm.com/pages/faq
- group: company
  title: ''
  type: About
  url: https://www.sibionicscgm.com/pages/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.sibionicscgm.com/blogs/sibionics-knowledge-hub
- group: company
  title: ''
  type: Newsroom
  url: https://www.sibionicscgm.com/pages/newsroom
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sibionicscgm.com/pages/terms-of-service-o
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sibionicscgm.com/pages/privacy-policy
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCtb30X9emGO6gLP1tiirUVA
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/SibionicsCGM
coverage:
  checked: '2026-12-24'
  detail: SIBIONICS publishes no developer program or API for its GS1 CGM or glucose data; the only machine-readable surface is the Shopify-provided UCP shopping MCP on its store domain, advertised in its llms.txt.
  evidence:
  - status: 200
    url: https://www.sibionicscgm.com/llms.txt
  - status: 200
    url: https://www.sibionicscgm.com/.well-known/ucp
  - status: 200
    url: https://www.sibionicscgm.com/api/ucp/mcp
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: SIBIONICS is a continuous glucose monitoring (CGM) brand operated by Shenzhen Silicon-based Intelligent Technology Co., Ltd., founded in Shenzhen, China in 2015. It makes the GS1 CGM, a calibration-free, 14-day wearable glucose sensor that needs no scanning, paired with the SIBIONICS mobile app for people managing type 1 and type 2 diabetes, and sells it worldwide alongside clinical resources, a learning center and a research fund. No public developer API or documentation is published on its website.
examples:
- key_count: 3
  name: SIBIONICS Ucp Mcp Tools List
  slug: sibionics-ucp-mcp-tools-list
image: https://www.sibionicscgm.com/cdn/shop/files/Logo-01.png?v=1699054492
layout: provider
mcp_servers:
- description: Shopify-native Universal Commerce Protocol (UCP) MCP endpoint for the SIBIONICS online store, advertised in the store's own llms.txt and /.well-known/ucp profile. It is a storefront commerce surface (
  name: SIBIONICS Store UCP MCP Server
  slug: sibionics-store-ucp-mcp-server
modified: '2026-12-24'
name: SIBIONICS
nav: Providers
network: true
overview: 'SIBIONICS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Continuous Glucose Monitoring, Diabetes, and Healthcare.


  SIBIONICS''s developer surface includes authentication, getting-started guide, support, FAQ, engineering blog, YouTube channel, and 19 more developer resources.'
plans:
- name: SIBIONICS Plans Pricing
  plan_count: 0
  slug: sibionics-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: SIBIONICS Rate Limits
  slug: sibionics-rate-limits
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    base: 25.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.21
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 76.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SIBIONICS Authentication
  slug: sibionics-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: SIBIONICS Domain Security
  slug: sibionics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sibionics
tags:
- Company
- Medical Devices
- Continuous Glucose Monitoring
- Diabetes
- Healthcare
- Wearables
- Digital Health
website: https://www.sibionicscgm.com/
---
