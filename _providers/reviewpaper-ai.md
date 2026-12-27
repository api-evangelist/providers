---
access_model:
  confidence: medium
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
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only MCP server provides tools for AI agents to access venue review forms, deadlines, LLM policies, and other data.
  name: ReviewPaper AI API
  slug: reviewpaper-ai-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/reviewpaper-ai/mcp/reviewpaper-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/reviewpaper-ai-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/reviewpaper-ai/plans/reviewpaper-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reviewpaper-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/reviewpaper-ai/llms/reviewpaper-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reviewpaper-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/reviewpaper-ai/mcp/reviewpaper-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reviewpaper-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/reviewpaper-ai/well-known/reviewpaper-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reviewpaper-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/reviewpaper-ai/hosts/reviewpaper-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reviewpaper-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/reviewpaper-ai/vendors/reviewpaper-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reviewpaper-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://reviewpaper.ai/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://reviewpaper.ai/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://reviewpaper.ai/developers
- group: auth
  href: https://artifacts.apis.io/reviewpaper-ai/security/reviewpaper-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reviewpaper-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reviewpaper.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://reviewpaper.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reviewpaper.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reviewpaper.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reviewpaper-ai
- group: commercial
  href: https://artifacts.apis.io/reviewpaper-ai/terms/reviewpaper-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reviewpaper-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reviewpaper-ai/privacy/reviewpaper-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reviewpaper-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reviewpaper-ai/eligibility/reviewpaper-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reviewpaper-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/reviewpaper-ai/ai-preferences/reviewpaper-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/reviewpaper-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/reviewpaper-ai/data-license/reviewpaper-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reviewpaper-ai-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: Developer portal provides only a read‑only MCP server with no OpenAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://reviewpaper.ai/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: ReviewPaper.ai is an AI-powered platform that generates peer‑review style feedback for academic papers submitted to major conferences such as NeurIPS, ICLR, and ACL. By simulating the exact review format of each venue, it provides a predicted score, a ranked list of suggested improvements, and the ability to iteratively re‑review revised drafts or draft rebuttals. The service offers three free reviews per user and aims to help researchers strengthen their submissions before official review.
image: https://reviewpaper.ai/opengraph-image-pwu6ef?2656ec22fbde9d58
layout: provider
mcp_servers:
- description: Remote MCP server at reviewpaper.ai.
  name: reviewpaper-ai MCP Server
  slug: reviewpaper-ai-mcp-yml
modified: '2026-10-30'
name: reviewpaper-ai
nav: Providers
network: true
overview: 'reviewpaper-ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Peer Review, Academic, Natural Language Processing, and Research Tools.


  reviewpaper-ai''s developer surface includes documentation, getting-started guide, pricing, and 18 more developer resources.'
plans:
- name: reviewpaper-ai Plans Pricing
  plan_count: 3
  slug: reviewpaper-ai-plans-pricing
random_paper: 1
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 18.4
      score: 15.2
      weight: 0.15
    base: 28.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.5
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.7
    operational_transparency: 4.8
  previous_composite: 28.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reviewpaper-ai/reviewpaper-ai-2026-11-03T142230.png
security:
- kind: authentication
  name: reviewpaper-ai Authentication
  slug: reviewpaper-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: reviewpaper-ai Domain Security
  slug: reviewpaper-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: reviewpaper-ai
tags:
- Artificial Intelligence
- Peer Review
- Academic
- Natural Language Processing
- Research Tools
website: https://reviewpaper.ai/
---
