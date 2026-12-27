---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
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
    mcp_registry_listing: hosted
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
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server that lets Claude and ChatGPT find packaging models, generate dielines (PDF and SVG, no account needed), create packaging, social and presentation designs in a Creadal account, export
  name: Creadal MCP Server
  slug: creadal-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/creadal-com/rate-limits/creadal-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/creadal-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/creadal-com/plans/creadal-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/creadal-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/creadal-com/conventions/creadal-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/creadal-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/creadal-com/authentication/creadal-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/creadal-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/creadal-com/scopes/creadal-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/creadal-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/creadal-com/lifecycle/creadal-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/creadal-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/creadal-com/conformance/creadal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/creadal-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/creadal-com/llms/creadal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/creadal-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/creadal-com/mcp/creadal-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/creadal-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/creadal-com/well-known/creadal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/creadal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/creadal-com/hosts/creadal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/creadal-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/creadal-com/integrations/creadal-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/creadal-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/creadal-com/security/creadal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creadal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://creadal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://creadal.com/mcp-server/
- group: commercial
  title: ''
  type: Pricing
  url: https://creadal.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://creadal.com/support/
- group: start
  title: ''
  type: SignUp
  url: https://creadal.com/signup/
- group: start
  title: ''
  type: Login
  url: https://creadal.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://creadal.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://creadal.com/legal/privacy/
- group: operate
  title: ''
  type: Contact
  url: https://creadal.com/legal/contact/
- group: other
  href: https://artifacts.apis.io/creadal-com/privacy/creadal-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/creadal-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/creadal-com/terms/creadal-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/creadal-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/creadal-com/eligibility/creadal-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/creadal-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/creadal-com/data-license/creadal-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/creadal-com-data-license.yml
created: '2026-11-04'
description: Creadal (creadal.com) is an online design platform for social media posts, print, presentations and product packaging. It offers hundreds of free templates, a stock library of backgrounds, illustrations, icons and 3D packaging, a free dieline generator for boxes, labels and pouches, and a Packaging Studio that renders designs as 3D mockups and print-ready PDFs. Creadal publishes a remote MCP server (https://creadal.com/mcp, registered as com.creadal/packaging) so Claude and ChatGPT can create packaging designs and dielines from plain-language requests. Payments are handled by Paddle as Merchant of Record; the site is offered in eleven languages.
image: https://creadal.com/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at creadal.com over streamable HTTP requiring OAuth; 15 tools listed.
  name: Creadal MCP Server
  slug: creadal
modified: '2026-11-04'
name: Creadal
nav: Providers
network: true
overview: 'Creadal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design, Templates, Packaging, and Mockups.


  Creadal''s developer surface includes authentication, documentation, pricing, support, signup flow, and 21 more developer resources.'
plans:
- name: Creadal Plans Pricing
  plan_count: 3
  slug: creadal-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: Creadal Rate Limits
  slug: creadal-com-rate-limits
scopes:
- name: Creadal Scopes
  scope_count: 3
  slug: creadal-com-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 15.1
      score: 31.3
      weight: 0.15
    base: 32.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.6
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Creadal Authentication
  slug: creadal-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Creadal Domain Security
  slug: creadal-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: creadal-com
tags:
- Company
- Design
- Templates
- Packaging
- Mockups
- Dielines
- MCP
- Graphic Design
website: https://creadal.com/
---
