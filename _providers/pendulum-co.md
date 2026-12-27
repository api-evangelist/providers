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
    agentic_commerce: platform
    auth_clarity: false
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
  score: 9.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A remote Model Context Protocol server implementing the Universal Commerce Protocol for Pendulum's online store, letting agents search the product catalog, look up products, build and update carts and
  name: Pendulum Store Agent Commerce (UCP MCP)
  slug: pendulum-store-ucp-mcp
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/pendulum-co/rate-limits/pendulum-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pendulum-co-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/pendulum-co/conventions/pendulum-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pendulum-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/pendulum-co/conventions/pendulum-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pendulum-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/pendulum-co/conformance/pendulum-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pendulum-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pendulum-co/llms/pendulum-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pendulum-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/pendulum-co/well-known/pendulum-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pendulum-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/pendulum-co/hosts/pendulum-co-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pendulum-co-hosts.yml
- group: build
  href: https://artifacts.apis.io/pendulum-co/integrations/pendulum-co-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pendulum-co-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pendulum-co/vendors/pendulum-co-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pendulum-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pendulum-co/security/pendulum-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pendulum-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pendulumlife.com/
- group: company
  title: ''
  type: Blog
  url: https://pendulumlife.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://pendulumlife.com/pages/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pendulumlife.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pendulumlife.com/policies/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://pendulumlife.com/account/login
- group: company
  title: ''
  type: Careers
  url: https://pendulumlife.com/pages/careers
- group: company
  title: ''
  type: Newsroom
  url: https://pendulumlife.com/pages/press
- group: company
  title: ''
  type: About
  url: https://pendulumlife.com/pages/story
created: '2026-12-23'
description: Pendulum (Pendulum Therapeutics, Inc., San Francisco) makes next-generation probiotics built on live strains such as Akkermansia muciniphila, including Pendulum Akkermansia, Pendulum Glucose Control and Pendulum Metabolic Daily, sold direct-to-consumer through its Shopify store at pendulumlife.com. It publishes no developer API of its own; its store exposes Shopify's agent-commerce surfaces, a Universal Commerce Protocol (UCP) MCP server for catalog search, carts, checkout and orders, advertised in the store's llms.txt and /.well-known/ucp profile.
image: https://pendulumlife.com/cdn/shop/files/Pendulum_Logo_Registered_Petal_8e91b0c1-3451-4839-871e-b0b2612e30f3.png?v=1621028826
layout: provider
mcp_servers:
- description: Remote MCP server at pendulumlife.com over streamable HTTP; 14 tools listed.
  name: Pendulum store MCP (Universal Commerce Protocol, Shopify-hosted)
  slug: pendulum-store-mcp-universal-commerce-protocol-shopify-hosted
modified: '2026-12-23'
name: Pendulum
nav: Providers
network: true
overview: 'Pendulum is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Probiotics, Health and Wellness, Microbiome, and E-Commerce.


  Pendulum''s developer surface includes engineering blog, support, and 17 more developer resources.'
plans:
- name: Pendulum Plans Pricing
  plan_count: 0
  slug: pendulum-co-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Pendulum Rate Limits
  slug: pendulum-co-rate-limits
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 21.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.03
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 76.7
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pendulum Domain Security
  slug: pendulum-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pendulum-co
tags:
- Company
- Probiotics
- Health and Wellness
- Microbiome
- E-Commerce
- MCP
- Universal Commerce Protocol
- Shopify
website: https://pendulumlife.com/
---
