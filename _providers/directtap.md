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
    agentic_commerce: false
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
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/directtap/llms/directtap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/directtap-llms.txt
- group: agent
  href: https://artifacts.apis.io/directtap/mcp/directtap-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/directtap-mcp.yml
- group: other
  href: https://artifacts.apis.io/directtap/hosts/directtap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/directtap-hosts.yml
- group: other
  href: https://artifacts.apis.io/directtap/vendors/directtap-vendors.yml
  title: ''
  type: Vendors
  url: vendors/directtap-vendors.yml
- group: auth
  href: https://artifacts.apis.io/directtap/security/directtap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/directtap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://directtap.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://directtap.ai/for-restaurants
- group: commercial
  title: ''
  type: Pricing
  url: https://directtap.ai/for-restaurants#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://directtap.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://directtap.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://directtap.ai/contact
- group: start
  title: ''
  type: SignUp
  url: https://directtap.ai/register
- group: commercial
  href: https://artifacts.apis.io/directtap/terms/directtap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/directtap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/directtap/privacy/directtap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/directtap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/directtap/eligibility/directtap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/directtap-eligibility.yml
coverage:
  checked: '2026-10-16'
  detail: The DirectTap website serves only a JavaScript shell and no machine‑readable API specification was found.
  evidence:
  - status: 200
    url: https://directtap.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-16'
description: DirectTap is a zero‑commission restaurant ordering platform that enables independent restaurants to accept online orders directly from customers, keeping 100% of the sale. Founded in 2024 by Tahir Hussain and Tushar Kale under Unoecom Inc, DirectTap provides each restaurant with its own branded ordering page, customer relationship tools, and a marketplace‑free experience. The service aims to eliminate the 20‑30% fees charged by third‑party delivery apps, helping local eateries retain revenue and build direct customer connections. The platform is SaaS‑based, offering registration, menu management, and order processing without hidden fees.
image: https://directtap.ai/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at directtap.ai.
  name: DirectTap MCP Server
  slug: directtap-mcp-yml
modified: '2026-10-16'
name: DirectTap
nav: Providers
network: true
overview: 'DirectTap is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Software-as-a-Service, Marketplace, Zero-Commission, and Ordering.


  DirectTap''s developer surface includes documentation, pricing, support, signup flow, and 11 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.02
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 6.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/directtap/directtap-2026-11-03T130745.png
security:
- kind: domain-security
  name: DirectTap Domain Security
  slug: directtap-domain-security
  summary_line: TLSv1.3 · DMARC
slug: directtap
tags:
- Restaurant
- Software-as-a-Service
- Marketplace
- Zero-Commission
- Ordering
website: https://directtap.ai/
---
