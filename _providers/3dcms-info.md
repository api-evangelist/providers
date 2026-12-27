---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP server that turns natural‑language prompts into 3D content.
  name: 3dCMS MCP API
  slug: 3dcms-mcp-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/3dcms-info/plans/3dcms-info-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/3dcms-info-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/3dcms-info/security/3dcms-info-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/3dcms-info-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/3dcms-info/llms/3dcms-info-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/3dcms-info-llms.txt
- group: other
  href: https://artifacts.apis.io/3dcms-info/a2a/3dcms-info-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/3dcms-info-a2a.yml
- group: agent
  href: https://artifacts.apis.io/3dcms-info/mcp/3dcms-info-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/3dcms-info-mcp.yml
- group: auth
  href: https://artifacts.apis.io/3dcms-info/well-known/3dcms-info-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/3dcms-info-security.txt
- group: agent
  href: https://artifacts.apis.io/3dcms-info/well-known/3dcms-info-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/3dcms-info-well-known.yml
- group: other
  href: https://artifacts.apis.io/3dcms-info/hosts/3dcms-info-hosts.yml
  title: ''
  type: Hosts
  url: hosts/3dcms-info-hosts.yml
- group: other
  href: https://artifacts.apis.io/3dcms-info/vendors/3dcms-info-vendors.yml
  title: ''
  type: Vendors
  url: vendors/3dcms-info-vendors.yml
- group: auth
  href: https://artifacts.apis.io/3dcms-info/security/3dcms-info-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/3dcms-info-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/3dcms-info/security/3dcms-info-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/3dcms-info-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://3dcms.info/
- group: docs
  title: ''
  type: Documentation
  url: https://3dcms.info/learn/
- group: start
  title: ''
  type: GettingStarted
  url: https://3dcms.info/learn/
- group: operate
  title: ''
  type: Support
  url: https://3dcms.info/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://3dcms.info/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://3dcms.info/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://3dcms.info/privacy
- group: commercial
  href: https://artifacts.apis.io/3dcms-info/terms/3dcms-info-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/3dcms-info-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/3dcms-info/privacy/3dcms-info-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/3dcms-info-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/3dcms-info/eligibility/3dcms-info-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/3dcms-info-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/3dcms-info/data-license/3dcms-info-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/3dcms-info-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: MCP endpoint requires a Bearer token, preventing contract retrieval.
  evidence:
  - status: 401
    url: https://3dcms.info/mcp
  reason: auth-required
  state: gated
created: '2026-10-31'
description: 3dCMS is a web‑based platform that lets users build explorable 3D websites directly in the browser. It offers a visual editor, AI‑assisted scene creation via Claude, ChatGPT, Gemini, and other large language models, and an MCP server that turns natural‑language prompts into 3D content. Pages are published as fully crawlable HTML with their own URLs, enabling SEO‑friendly 3D experiences without writing code. The platform includes templates, a knowledge base, pricing plans, and a contact channel for support.
image: https://3dcms.info/og-3dcms.png
layout: provider
mcp_servers:
- description: Remote MCP server at 3dcms.info requiring OAuth.
  name: 3dCMS MCP Server
  slug: 3dcms-info-mcp-yml
modified: '2026-10-31'
name: 3dCMS
nav: Providers
network: true
overview: '3dCMS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include 3D, Website Builder, No-Code, Artificial Intelligence, and MCP.


  3dCMS''s developer surface includes documentation, getting-started guide, support, pricing, and 18 more developer resources.'
plans:
- name: 3dCMS Plans Pricing
  plan_count: 4
  slug: 3dcms-info-plans-pricing
random_paper: 27
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 27.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.18
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/3dcms-info/3dcms-info-2026-12-08T090707.png
security:
- kind: domain-security
  name: 3dCMS Domain Security
  slug: 3dcms-info-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 3dCMS Vulnerability Disclosure
  slug: 3dcms-info-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: 3dcms-info
tags:
- 3D
- Website Builder
- No-Code
- Artificial Intelligence
- MCP
- Content Management
website: https://3dcms.info/
---
