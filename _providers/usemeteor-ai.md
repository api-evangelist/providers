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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/usemeteor-ai/plans/usemeteor-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usemeteor-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/usemeteor-ai/llms/usemeteor-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usemeteor-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/usemeteor-ai/mcp/usemeteor-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usemeteor-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/usemeteor-ai/well-known/usemeteor-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usemeteor-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/usemeteor-ai/hosts/usemeteor-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usemeteor-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/usemeteor-ai/vendors/usemeteor-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usemeteor-ai-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://usemeteor.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://usemeteor.ai/signin
- group: auth
  href: https://artifacts.apis.io/usemeteor-ai/security/usemeteor-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usemeteor-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usemeteor.ai
- group: docs
  title: ''
  type: Documentation
  url: https://usemeteor.ai/connect
- group: company
  title: ''
  type: Blog
  url: https://usemeteor.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usemeteor.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usemeteor.ai/terms
- group: commercial
  href: https://artifacts.apis.io/usemeteor-ai/terms/usemeteor-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/usemeteor-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/usemeteor-ai/privacy/usemeteor-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/usemeteor-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/usemeteor-ai/eligibility/usemeteor-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/usemeteor-ai-eligibility.yml
coverage:
  checked: '2026-10-18'
  detail: The provider's documentation at /connect is HTML without a machine‑readable OpenAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://usemeteor.ai/connect
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-17'
description: Meteor (usemeteor.ai) provides an AI-driven job application platform that automatically matches users with relevant job openings, tailors resumes, and submits applications through supported job portals. Leveraging large language models, it streamlines the job search process for immigrants and international students, offering a free tier and paid credits for advanced features.
image: https://usemeteor.ai/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at usemeteor.ai requiring OAuth.
  name: Meteor (usemeteor.ai) MCP Server
  slug: usemeteor-ai-mcp-yml
modified: '2026-10-17'
name: Meteor (usemeteor.ai)
nav: Providers
network: true
overview: 'Meteor (usemeteor.ai) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Job Search, Automation, Immigration, and Resume.


  Meteor (usemeteor.ai)''s developer surface includes pricing, documentation, engineering blog, and 14 more developer resources.'
plans:
- name: Meteor (usemeteor.ai) Plans Pricing
  plan_count: 1
  slug: usemeteor-ai-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 20.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.76
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 20.8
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
screenshot: https://apis.io/screenshots/usemeteor-ai/usemeteor-ai-2026-11-03T145533.png
security:
- kind: domain-security
  name: Meteor (usemeteor.ai) Domain Security
  slug: usemeteor-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: usemeteor-ai
tags:
- Artificial Intelligence
- Job Search
- Automation
- Immigration
- Resume
- Company
website: https://usemeteor.ai
---
