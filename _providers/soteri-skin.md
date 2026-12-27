---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server implementing the Universal Commerce Protocol for the Soteri Skin store, provided by Shopify under the store hostname. Agents can search the product catalog, look u
  name: Soteri Skin UCP Shopping MCP
  slug: soteri-skin-ucp-shopping-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/soteri-skin/rate-limits/soteri-skin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/soteri-skin-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/soteri-skin/conventions/soteri-skin-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/soteri-skin-conventions.yml
- group: design
  href: https://artifacts.apis.io/soteri-skin/conventions/soteri-skin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/soteri-skin-conventions.yml
- group: auth
  href: https://artifacts.apis.io/soteri-skin/authentication/soteri-skin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soteri-skin-authentication.yml
- group: auth
  href: https://artifacts.apis.io/soteri-skin/scopes/soteri-skin-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/soteri-skin-scopes.yml
- group: design
  href: https://artifacts.apis.io/soteri-skin/lifecycle/soteri-skin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/soteri-skin-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/soteri-skin/conformance/soteri-skin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soteri-skin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/soteri-skin/llms/soteri-skin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soteri-skin-llms.txt
- group: agent
  href: https://artifacts.apis.io/soteri-skin/mcp/soteri-skin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/soteri-skin-mcp.yml
- group: agent
  href: https://artifacts.apis.io/soteri-skin/well-known/soteri-skin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/soteri-skin-well-known.yml
- group: other
  href: https://artifacts.apis.io/soteri-skin/hosts/soteri-skin-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/soteri-skin-hosts.yml
- group: build
  href: https://artifacts.apis.io/soteri-skin/integrations/soteri-skin-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/soteri-skin-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/soteri-skin/vendors/soteri-skin-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/soteri-skin-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/soteriskin
- group: auth
  href: https://artifacts.apis.io/soteri-skin/security/soteri-skin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soteri-skin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soteriskin.com/
- group: company
  title: ''
  type: Blog
  url: https://soteriskin.com/blogs/recent-post
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soteriskin.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soteriskin.com/policies/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://soteriskin.com/pages/contact-us
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://soteriskin.com/policies/privacy-policy
created: '2026-12-23'
description: 'Soteri Skin is a Y Combinator-backed skincare company in El Cerrito, California, that makes clinically tested, non-steroidal, over-the-counter eczema relief creams which correct and stabilize skin pH for barrier repair, sold direct to consumers through its Shopify online store. The store exposes an agent commerce surface: a Universal Commerce Protocol (UCP) profile and a remote MCP server for catalog search, carts, checkout and orders, plus llms.txt and agents.md guidance for shopping agents.'
image: https://soteriskin.com/cdn/shop/files/Feature_Image-home.webp
layout: provider
mcp_servers:
- description: Remote MCP server at soteriskin.com; 14 tools listed.
  name: Soteri Skin UCP shopping MCP server
  slug: universal-commerce
modified: '2026-12-23'
name: Soteri Skin
nav: Providers
network: true
overview: 'Soteri Skin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Skincare, Eczema, Health, and E-Commerce.


  Soteri Skin''s developer surface includes authentication, engineering blog, support, and 18 more developer resources.'
plans:
- name: Soteri Skin Plans Pricing
  plan_count: 0
  slug: soteri-skin-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Soteri Skin Rate Limits
  slug: soteri-skin-rate-limits
scopes:
- name: Soteri Skin Scopes
  scope_count: 6
  slug: soteri-skin-scopes
  summary_line: 6 scopes
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 12.1
      score: 27.3
      weight: 0.15
    base: 21.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.04
  coverage:
    artifact_dirs: 15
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
    operational_transparency: 23.8
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Soteri Skin Authentication
  slug: soteri-skin-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Soteri Skin Domain Security
  slug: soteri-skin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: soteri-skin
tags:
- Company
- Skincare
- Eczema
- Health
- E-Commerce
- Direct to Consumer
- Universal Commerce Protocol
- MCP
- Shopify
website: https://soteriskin.com/
---
