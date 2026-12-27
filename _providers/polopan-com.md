---
access_model:
  confidence: medium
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
    auth_clarity: false
    cli: false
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
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/polopan-com/plans/polopan-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polopan-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/polopan-com/llms/polopan-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polopan-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/polopan-com/mcp/polopan-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/polopan-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/polopan-com/hosts/polopan-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/polopan-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://polopan.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://polopan.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://polopan.com/pricing/
- group: auth
  href: https://artifacts.apis.io/polopan-com/security/polopan-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polopan-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://polopan.com/
- group: commercial
  href: https://artifacts.apis.io/polopan-com/terms/polopan-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/polopan-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/polopan-com/privacy/polopan-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/polopan-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/polopan-com/eligibility/polopan-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/polopan-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/polopan-com/ai-preferences/polopan-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/polopan-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/polopan-com/data-license/polopan-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/polopan-com-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: Polopan offers a consumer AI styling service but provides no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://polopan.com/
  reason: no-developer-program
  state: none
created: '2026-10-30'
description: Polopan offers a free AI-powered personal stylist platform that curates a discovery-first fashion experience. Leveraging advanced machine learning, the service provides users with a personalized feed of clothing recommendations, helping them discover items they want to wear before they even know what to search for. The platform aims to democratize fashion advice, making AI-driven styling accessible to everyone, and integrates with e‑commerce partners to facilitate seamless shopping.
image: https://polopan.com/wp-content/uploads/2025/11/cropped-logo1024.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp-server.polopan.com.
  name: polopan-com MCP Server
  slug: polopan-com-mcp-yml
modified: '2026-10-30'
name: polopan-com
nav: Providers
network: true
overview: 'polopan-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Fashion, Personal Stylist, and E-Commerce.


  polopan-com''s developer surface includes pricing and 13 more developer resources.'
plans:
- name: polopan-com Plans Pricing
  plan_count: 2
  slug: polopan-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: polopan-com Rate Limits
  slug: polopan-com-rate-limits
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 17.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.55
  coverage:
    artifact_dirs: 26
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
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
  previous_composite: 16.5
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/polopan-com/polopan-com-2026-11-03T141356.png
security:
- kind: authentication
  name: polopan-com Authentication
  slug: polopan-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: polopan-com Domain Security
  slug: polopan-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: polopan-com
tags:
- Company
- Artificial Intelligence
- Fashion
- Personal Stylist
- E-Commerce
website: https://polopan.com/
---
