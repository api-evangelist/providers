---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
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
    dynamic_client_registration: false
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
  score: 18.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic API for ezFlipAI offering image appraisal, pricing, and listing capabilities for developers and AI agents.
  name: ezFlipAI API
  slug: ezflipai-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/ezflipai-com/plans/ezflipai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ezflipai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ezflipai-com/components/ezflipai-com-components.yml
  title: ''
  type: Components
  url: components/ezflipai-com-components.yml
- group: agent
  href: https://artifacts.apis.io/ezflipai-com/llms/ezflipai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ezflipai-com-llms.txt
- group: build
  href: https://artifacts.apis.io/ezflipai-com/mcp/ezflipai-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ezflipai-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ezflipai-com/mcp/ezflipai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ezflipai-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ezflipai-com/well-known/ezflipai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ezflipai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ezflipai-com/hosts/ezflipai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ezflipai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ezflipai-com/vendors/ezflipai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ezflipai-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ezflipai-com/security/ezflipai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ezflipai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ezflipai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ezflipai.com/docs
- group: company
  title: ''
  type: Blog
  url: https://ezflipai.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ezflipai.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ezflipai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ezflipai.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://ezflipai.com/guides
- group: commercial
  href: https://artifacts.apis.io/ezflipai-com/terms/ezflipai-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ezflipai-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ezflipai-com/privacy/ezflipai-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ezflipai-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ezflipai-com/eligibility/ezflipai-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ezflipai-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ezflipai-com/data-license/ezflipai-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ezflipai-com-data-license.yml
coverage:
  checked: '2026-11-07'
  detail: API documentation and spec are behind a sign‑in page requiring an account.
  evidence:
  - status: 200
    url: https://ezflipai.com/for-developers
  reason: auth-required
  state: gated
created: '2026-11-07'
description: ezFlipAI provides an AI-powered platform that identifies, appraises, and lists estate items from a single photo. Users can snap a picture of any object, receive a defensible resale price backed by real sold comps from eBay and other sources, and instantly push a marketplace listing. The service offers free and paid plans for resellers, agents, and developers, including an API for programmatic access.
image: https://ezflipai.com/__l5e/assets-v1/c5fca657-3fc1-4bc3-a01e-ff7e1b9eda5a/ezflipai-transparent-logo-600x200.png
layout: provider
mcp_servers:
- description: Remote MCP server at ezflipai.com.
  name: ezFlipAI MCP Server
  slug: ezflipai-com-mcp-yml
modified: '2026-11-07'
name: ezFlipAI
nav: Providers
network: true
overview: 'ezFlipAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Recognition, Valuation, Marketplace, and E-Commerce.


  ezFlipAI''s developer surface includes documentation, engineering blog, pricing, getting-started guide, and 16 more developer resources.'
plans:
- name: ezFlipAI Plans Pricing
  plan_count: 4
  slug: ezflipai-com-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: ezFlipAI Rate Limits
  slug: ezflipai-com-rate-limits
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 24.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.18
  coverage:
    artifact_dirs: 25
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.2
  provenance:
    conformance: unknown
    mcp: derived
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
security:
- kind: authentication
  name: ezFlipAI Authentication
  slug: ezflipai-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ezFlipAI Domain Security
  slug: ezflipai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ezflipai-com
tags:
- Artificial Intelligence
- Image Recognition
- Valuation
- Marketplace
- E-Commerce
website: https://ezflipai.com/
---
