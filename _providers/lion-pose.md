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
    idempotency: derived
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
  score: 12.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Universal Commerce Protocol (UCP) MCP server for the Lion Pose online store, advertised in lionpose.com/llms.txt and the store''s /.well-known/ucp profile for product discovery, carts and checkout. It '
  name: Lion Pose Storefront UCP MCP Server
  slug: lion-pose-storefront-ucp-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/lion-pose/rate-limits/lion-pose-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lion-pose-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lion-pose/conventions/lion-pose-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lion-pose-conventions.yml
- group: design
  href: https://artifacts.apis.io/lion-pose/conventions/lion-pose-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lion-pose-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lion-pose/authentication/lion-pose-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lion-pose-authentication.yml
- group: design
  href: https://artifacts.apis.io/lion-pose/lifecycle/lion-pose-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lion-pose-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lion-pose/conformance/lion-pose-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lion-pose-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lion-pose/llms/lion-pose-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lion-pose-llms.txt
- group: agent
  href: https://artifacts.apis.io/lion-pose/mcp/lion-pose-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lion-pose-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lion-pose/well-known/lion-pose-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lion-pose-well-known.yml
- group: other
  href: https://artifacts.apis.io/lion-pose/hosts/lion-pose-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lion-pose-hosts.yml
- group: build
  href: https://artifacts.apis.io/lion-pose/integrations/lion-pose-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lion-pose-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lion-pose/vendors/lion-pose-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lion-pose-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.lionpose.com/
- group: auth
  href: https://artifacts.apis.io/lion-pose/security/lion-pose-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lion-pose-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lionpose.com/
- group: company
  title: ''
  type: About
  url: https://lionpose.com/pages/about-us
- group: operate
  title: ''
  type: Contact
  url: https://lionpose.com/pages/contact
- group: operate
  title: ''
  type: Support
  url: https://help.lionpose.com/en-US
- group: company
  title: ''
  type: Blog
  url: https://lionpose.com/blogs/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lionpose.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lionpose.com/policies/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lionpose
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/lionpose
- group: other
  title: ''
  type: TikTok
  url: https://tiktok.com/@lionpose
created: '2026-12-23'
description: Lion Pose is a Y Combinator-backed skincare brand whose stated mission is to raise the bar for clinical testing in skincare by including more skin types, tones, and textures. It formulates products with Harvard-trained dermatologists, including peptide barrier-repair creams, azelaic and AHA dark-spot serums, mineral tinted SPF, balm cleansers and lip balms, sold direct-to-consumer through its Shopify-powered online store and through authorized retailers. No public developer API, documentation or developer portal was found on its site.
examples:
- key_count: 3
  name: Lion Pose Ucp Mcp Initialize
  slug: lion-pose-ucp-mcp-initialize
- key_count: 3
  name: Lion Pose Ucp Mcp Tools List
  slug: lion-pose-ucp-mcp-tools-list
image: https://lionpose.com/cdn/shop/files/Orange_2x_75a6c2ed-3bfe-4ce6-8a32-ccbc8eb8bb5a.png?height=628&pad_color=fff&v=1687186916&width=1200
layout: provider
mcp_servers:
- description: 'Universal Commerce Protocol (UCP) MCP server for the Lion Pose Shopify storefront, advertised in lionpose.com/llms.txt and the store /.well-known/ucp profile. Operated by Shopify on the store domain. '
  name: Lion Pose Storefront UCP MCP Server
  slug: universal-commerce
modified: '2026-12-23'
name: Lion Pose
nav: Providers
network: true
overview: 'Lion Pose is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Skincare, Beauty, Consumer Products, and E-Commerce.


  Lion Pose''s developer surface includes authentication, documentation, support, engineering blog, and 20 more developer resources.'
plans:
- name: Lion Pose Plans Pricing
  plan_count: 0
  slug: lion-pose-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: Lion Pose Rate Limits
  slug: lion-pose-rate-limits
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 21.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.84
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Lion Pose Authentication
  slug: lion-pose-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Lion Pose Domain Security
  slug: lion-pose-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lion-pose
tags:
- Company
- Skincare
- Beauty
- Consumer Products
- E-Commerce
- Dermatology
- Y Combinator
website: https://lionpose.com/
---
