---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Zestli's remote MCP server (serverInfo "Zestli Commerce Gateway" v1.0.1) for searching bookable stays, tours, activities, dining, tastings, rentals and rides with exact prices, terms and live availabi
  name: Zestli Commerce Gateway (MCP)
  slug: zestli-commerce-mcp
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/zestli-ai/plans/zestli-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zestli-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zestli-ai/components/zestli-ai-components.yml
  title: ''
  type: Components
  url: components/zestli-ai-components.yml
- group: design
  href: https://artifacts.apis.io/zestli-ai/conventions/zestli-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zestli-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/zestli-ai/conventions/zestli-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zestli-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/zestli-ai/authentication/zestli-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zestli-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zestli-ai/scopes/zestli-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zestli-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/zestli-ai/lifecycle/zestli-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zestli-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zestli-ai/errors/zestli-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zestli-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/zestli-ai/conformance/zestli-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zestli-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zestli-ai/llms/zestli-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zestli-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/zestli-ai/well-known/zestli-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zestli-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/zestli-ai/well-known/zestli-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zestli-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/zestli-ai/hosts/zestli-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zestli-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/zestli-ai/integrations/zestli-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zestli-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zestli-ai/vendors/zestli-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zestli-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zestli-ai/security/zestli-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zestli-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zestli-ai/security/zestli-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zestli-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zestli.ai/
- group: company
  title: ''
  type: About
  url: https://zestli.ai/about
- group: operate
  title: ''
  type: Support
  url: https://zestli.ai/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://zestli.ai/operators/business-model
- group: start
  title: ''
  type: Login
  url: https://operator.zestli.ai/
- group: auth
  title: ''
  type: Security
  url: https://zestli.ai/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zestli.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zestli.ai/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://zestli.ai/llms.txt
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/zestli_ai/
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@Zestli_Travel
created: '2026-12-24'
description: Zestli is a booking service, operated by Zestli LLC (trade name Zestli AI) in Roanoke, Virginia, that lets travelers find and book local stays, tours, dining, tastings, rentals and rides through their own AI assistant or on zestli.ai, with live availability, clear terms and payer approval before every payment. Independent operators list offerings for $0/month and pay commission, creators earn a share for introducing operators, and assistants connect through Zestli's remote MCP server to search, quote and book offerings, with protected actions gated behind OAuth account linking.
examples:
- key_count: 3
  name: Zestli Mcp Initialize Response
  slug: zestli-ai-mcp-initialize-response
image: https://zestli.ai/brand/icon-512.png
json_schemas:
- name: Zestli Ai Mcp Tools List
  property_count: 0
  slug: zestli-ai-mcp-tools-list
layout: provider
mcp_servers:
- description: ''
  name: Zestli MCP Server
  slug: mcp
modified: '2026-12-24'
name: Zestli
nav: Providers
network: true
overview: 'Zestli is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Booking, Hospitality, and Tours and Activities.


  Zestli''s developer surface includes authentication, support, pricing, and 25 more developer resources.'
plans:
- name: Zestli Plans Pricing
  plan_count: 9
  slug: zestli-ai-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Zestli Rate Limits
  slug: zestli-ai-rate-limits
scopes:
- name: Zestli Scopes
  scope_count: 6
  slug: zestli-ai-scopes
  summary_line: 6 scopes
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 31.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.46
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.4
    catalog_earned_first_party: 12.0
    catalog_gap: 60.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 8.6
    developer_ergonomics: 25.6
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Zestli Authentication
  slug: zestli-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Zestli Domain Security
  slug: zestli-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Zestli Vulnerability Disclosure
  slug: zestli-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zestli-ai
tags:
- Company
- Travel
- Booking
- Hospitality
- Tours and Activities
- MCP
- AI Agents
- Commerce
website: https://zestli.ai/
---
