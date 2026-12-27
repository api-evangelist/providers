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
    auth_clarity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/innbeautyproject/llms/innbeautyproject-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/innbeautyproject-llms.txt
- group: agent
  href: https://artifacts.apis.io/innbeautyproject/mcp/innbeautyproject-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/innbeautyproject-mcp.yml
- group: agent
  href: https://artifacts.apis.io/innbeautyproject/well-known/innbeautyproject-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/innbeautyproject-well-known.yml
- group: other
  href: https://artifacts.apis.io/innbeautyproject/hosts/innbeautyproject-hosts.yml
  title: ''
  type: Hosts
  url: hosts/innbeautyproject-hosts.yml
- group: other
  href: https://artifacts.apis.io/innbeautyproject/vendors/innbeautyproject-vendors.yml
  title: ''
  type: Vendors
  url: vendors/innbeautyproject-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.innbeautyproject.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.innbeautyproject.com/policies/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.innbeautyproject.com/account/login
- group: auth
  href: https://artifacts.apis.io/innbeautyproject/security/innbeautyproject-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/innbeautyproject-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.innbeautyproject.com
coverage:
  checked: '2026-12-04'
  detail: API reference page https://www.innbeautyproject.com/api returns no machine‑readable spec and only a JavaScript‑rendered interface.
  evidence:
  - status: 200
    url: https://www.innbeautyproject.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: INNBEAUTY Project™ offers clinical skincare products focused on high‑performance, high‑value formulations. The brand emphasizes dermatologist‑tested, clinically proven results, providing a range of moisturizers, serums, eye‑care, and specialty treatments. Founded by industry veterans, the company aims to fill a market gap with effective, affordable skincare solutions.
image: http://www.innbeautyproject.com/cdn/shop/files/innbp-logo.png?height=628&pad_color=fff&v=1658348506&width=1200
layout: provider
mcp_servers:
- description: Remote MCP server at inn-beauty-project.myshopify.com.
  name: INNBEAUTY Project MCP Server
  slug: innbeautyproject-mcp-yml
modified: '2026-12-04'
name: INNBEAUTY Project
nav: Providers
network: true
overview: INNBEAUTY Project is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Skincare, Clinical, Cosmetics, and E-Commerce.
random_paper: 14
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.86
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/innbeautyproject/innbeautyproject-2026-12-08T220630.png
security:
- kind: domain-security
  name: INNBEAUTY Project Domain Security
  slug: innbeautyproject-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: innbeautyproject
tags:
- Company
- Skincare
- Clinical
- Cosmetics
- E-Commerce
- Health
website: https://www.innbeautyproject.com
---
