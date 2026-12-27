---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Enterprise (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
  try_now: true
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
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: An OAuth-protected MCP endpoint observed at https://api.skypher.co/mcp. The host's own protected-resource document (/.well-known/oauth-protected-resource) names resource https://api.skypher.co/mcp, re
  name: Skypher MCP Server (observed, undocumented)
  slug: skypher-mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/skypher/plans/skypher-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skypher-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/skypher/authentication/skypher-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skypher-authentication.yml
- group: auth
  href: https://artifacts.apis.io/skypher/scopes/skypher-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/skypher-scopes.yml
- group: design
  href: https://artifacts.apis.io/skypher/lifecycle/skypher-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skypher-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skypher/conformance/skypher-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skypher-conformance.yml
- group: agent
  href: https://artifacts.apis.io/skypher/llms/skypher-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skypher-llms.txt
- group: agent
  href: https://artifacts.apis.io/skypher/well-known/skypher-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skypher-well-known.yml
- group: other
  href: https://artifacts.apis.io/skypher/hosts/skypher-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/skypher-hosts.yml
- group: build
  href: https://artifacts.apis.io/skypher/integrations/skypher-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/skypher-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skypher/vendors/skypher-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/skypher-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skypher/security/skypher-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skypher-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.skypher.co/
- group: company
  title: ''
  type: Blog
  url: https://www.skypher.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.skypher.co/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.skypher.co/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.skypher.co/faq
- group: build
  title: ''
  type: Integrations
  url: https://www.skypher.co/integrations
- group: company
  title: ''
  type: About
  url: https://www.skypher.co/about-us
- group: start
  title: ''
  type: Login
  url: https://app.skypher.co/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.skypher.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skypher.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skypher.co/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Skypher runs a live MCP server at api.skypher.co/mcp behind OAuth (its protected-resource document names auth.skypher.co and scope offline_access), but no public docs, contract or developer onboarding are published anywhere on www.skypher.co, its llms.txt or its sitemap, so only Skypher account holders can use it.
  evidence:
  - status: 200
    url: https://api.skypher.co/.well-known/oauth-protected-resource
  - status: 405
    url: https://api.skypher.co/mcp
  - status: 200
    url: https://www.skypher.co/llms.txt
  - status: 200
    url: https://www.skypher.co/sitemap.xml
  reason: auth-required
  state: gated
created: '2026-12-23'
description: Skypher (Skypher, Inc., Paris and Wilmington, DE; backed by Y Combinator) builds AI agents that answer security questionnaires, RFPs and due diligence questionnaires (DDQs) from answers a team has already approved. Its platform covers questionnaire automation across third-party questionnaire portals, an agentic knowledge base that keeps approved answers current, RFP and DDQ automation, and a hosted Trust Center for deflecting security reviews.
image: https://cdn.prod.website-files.com/5efe96a2310d7d72045afbda/6b12fbc097035da7165685d0_skypher-share.png
layout: provider
modified: '2026-12-23'
name: Skypher
nav: Providers
network: true
overview: 'Skypher is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security Questionnaires, RFP Automation, Due Diligence Questionnaires, and Trust Center.


  Skypher''s developer surface includes authentication, engineering blog, pricing, support, FAQ, and 17 more developer resources.'
plans:
- name: Skypher Plans Pricing
  plan_count: 1
  slug: skypher-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Skypher Rate Limits
  slug: skypher-rate-limits
scopes:
- name: Skypher Scopes
  scope_count: 1
  slug: skypher-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    base: 23.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.22
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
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
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Skypher Authentication
  slug: skypher-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Skypher Domain Security
  slug: skypher-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skypher
tags:
- Company
- Security Questionnaires
- RFP Automation
- Due Diligence Questionnaires
- Trust Center
- Compliance
- Artificial Intelligence
- AI Agents
website: https://www.skypher.co/
---
