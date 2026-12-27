---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    mcp_registry_listing: listed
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
  score: 22.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/adweave-ai/plans/adweave-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adweave-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/adweave-ai/llms/adweave-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adweave-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/adweave-ai/mcp/adweave-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adweave-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/adweave-ai/well-known/adweave-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adweave-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/adweave-ai/hosts/adweave-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adweave-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/adweave-ai/vendors/adweave-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adweave-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adweave.ai/tos
- group: start
  title: ''
  type: Login
  url: https://adweave.ai/auth/login
- group: auth
  href: https://artifacts.apis.io/adweave-ai/security/adweave-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adweave-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adweave.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.adweave.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.adweave.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adweave.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/adweave-ai/terms/adweave-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adweave-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adweave-ai/privacy/adweave-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adweave-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adweave-ai/eligibility/adweave-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adweave-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/adweave-ai/data-license/adweave-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adweave-ai-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: No OpenAPI/AsyncAPI/GraphQL spec found after probing common spec endpoints on api.adweave.ai and adweave.ai.
  evidence:
  - status: 404
    url: https://api.adweave.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: AdWeave is an AI-powered media buying platform that connects Meta and TikTok ad accounts, offering campaign diagnosis, buyer personas, optimization recommendations, and a Claude plugin that generates creatives, launches campaigns, and closes the feedback loop—all from within Claude.
image: https://www.adweave.ai/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.adweave.ai.
  name: AdWeave MCP Server
  slug: adweave-ai-mcp-yml
modified: '2026-10-31'
name: AdWeave
nav: Providers
network: true
overview: 'AdWeave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Advertising, Media Buying, Claude Plugin, and Marketing.


  AdWeave''s developer surface includes pricing, engineering blog, and 15 more developer resources.'
plans:
- name: AdWeave Plans Pricing
  plan_count: 2
  slug: adweave-ai-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.12
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 1.2
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adweave-ai/adweave-ai-2026-12-08T091313.png
security:
- kind: domain-security
  name: AdWeave Domain Security
  slug: adweave-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: adweave-ai
tags:
- Artificial Intelligence
- Advertising
- Media Buying
- Claude Plugin
- Marketing
website: https://adweave.ai/
---
