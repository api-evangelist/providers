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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 15.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server implementing the Universal Commerce Protocol shopping and common services for the Flex storefront, advertised at flexfits.com/.well-known/ucp. Tools cover catalog '
  name: Flex UCP Shopping MCP Server
  slug: the-flex-company-ucp-shopping-mcp
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/the-flex-company/conformance/the-flex-company-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-flex-company-conformance.yml
- group: agent
  href: https://artifacts.apis.io/the-flex-company/llms/the-flex-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-flex-company-llms.txt
- group: agent
  href: https://artifacts.apis.io/the-flex-company/well-known/the-flex-company-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-flex-company-well-known.yml
- group: other
  href: https://artifacts.apis.io/the-flex-company/hosts/the-flex-company-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/the-flex-company-hosts.yml
- group: other
  href: https://artifacts.apis.io/the-flex-company/vendors/the-flex-company-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/the-flex-company-vendors.yml
- group: auth
  href: https://artifacts.apis.io/the-flex-company/security/the-flex-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-flex-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flexfits.com/
- group: company
  title: ''
  type: Blog
  url: https://flexfits.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://flexfits.com/pages/the-flex-co-newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flexfits.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flexfits.com/policies/terms-of-service
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://flexfits.com/pages/privacy-policy
created: '2026-12-21'
description: The Flex Company makes Flex, a US period-care brand selling disposable and reusable menstrual discs, the Flex Cup menstrual cup, pads and liners, and cycle-support supplements direct to consumers at flexfits.com, by subscription and in retail stores. Its Shopify storefront advertises a Universal Commerce Protocol (UCP) profile at /.well-known/ucp and a remote MCP shopping server that lets AI agents search the catalog, build carts and checkouts, and look up orders, plus a provider-authored llms.txt. Backed by Y Combinator.
image: https://flexfits.com/cdn/shop/files/Tile_1_Target_Reusable_Disc_1200x628_1.jpg?v=1776204744
layout: provider
mcp_servers:
- description: Remote MCP server at the-flex-company.myshopify.com; 14 tools listed.
  name: The Flex Company (Flex) UCP shopping MCP server
  slug: universal-commerce
modified: '2026-12-24'
name: The Flex Company
nav: Providers
network: true
overview: 'The Flex Company is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Products, Health, E-Commerce, and MCP.


  The Flex Company''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: The Flex Company Plans Pricing
  plan_count: 0
  slug: the-flex-company-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: The Flex Company Rate Limits
  slug: the-flex-company-rate-limits
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 12.1
      score: 19.0
      weight: 0.15
    base: 13.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.75
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 76.7
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Flex Company Domain Security
  slug: the-flex-company-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: the-flex-company
tags:
- Company
- Consumer Products
- Health
- E-Commerce
- MCP
- Universal Commerce Protocol
- Period Care
website: https://www.flexfits.com/
---
