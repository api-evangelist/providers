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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server ("Moving Helper", registered as io.github.ComeHomeAI/move-helper in the MCP registry) that lets AI agents such as Gemini, Claude and ChatGPT request photo-based moving estimates for '
  name: ComeHome.ai Moving Helper MCP Server
  slug: moving-helper-mcp
artifact_total: 5
common:
- group: build
  href: https://artifacts.apis.io/comehome-ai/integrations/comehome-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/comehome-ai-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/comehome-ai/plans/comehome-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/comehome-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/comehome-ai/lifecycle/comehome-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/comehome-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/comehome-ai/conformance/comehome-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/comehome-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/comehome-ai/llms/comehome-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comehome-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/comehome-ai/mcp/comehome-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/comehome-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/comehome-ai/hosts/comehome-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/comehome-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/comehome-ai/vendors/comehome-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/comehome-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/comehome-ai/security/comehome-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comehome-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.comehome.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.comehome.ai/for-ai-agents
- group: operate
  title: ''
  type: Support
  url: https://www.comehome.ai/r-faq
- group: company
  title: ''
  type: Blog
  url: https://www.comehome.ai/resources
- group: operate
  title: ''
  type: StatusPage
  url: https://stats.uptimerobot.com/gnX7O1PdZc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ComeHomeAI
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.comehome.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.comehome.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/100316965
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCNc0P9rwfm5Ai5ebAt9se1A
- group: other
  title: ''
  type: Email
  url: mailto:support@comehome.ai
- group: commercial
  href: https://artifacts.apis.io/comehome-ai/terms/comehome-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/comehome-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/comehome-ai/privacy/comehome-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comehome-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/comehome-ai/eligibility/comehome-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/comehome-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/comehome-ai/ai-preferences/comehome-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/comehome-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/comehome-ai/data-license/comehome-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/comehome-ai-data-license.yml
created: '2026-11-04'
description: 'ComeHome.ai (Come Home AI, Inc) builds AI software for the moving industry: a photo-based virtual moving survey that detects household items, estimates box counts, weight, volume and recommended truck size, and returns low/high moving cost ranges, plus LeadRank AI, which scores inbound leads so moving companies can focus on high-profit customers. It publishes a remote MCP server ("Moving Helper") so AI agents can request moving estimates for residents, who can opt in to a real quote from a mover.'
image: https://cdn.prod.website-files.com/65d3284d71bda6788ecc1860/65d328ea7b7c4bfdb7334541_webclip.png
layout: provider
mcp_servers:
- description: Official remote MCP server ("Moving Helper") published by Come Home AI, Inc and registered in the official MCP registry as io.github.ComeHomeAI/move-helper (version 0.0.3, status active, published 202
  name: ComeHome.ai Moving Helper MCP Server
  slug: comehome-ai-moving-helper-mcp-server
modified: '2026-11-04'
name: ComeHome.ai
nav: Providers
network: true
overview: 'ComeHome.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Moving, Moving Cost Estimates, Virtual Survey, and Computer Vision.


  ComeHome.ai''s developer surface includes documentation, support, engineering blog, YouTube channel, and 21 more developer resources.'
plans:
- name: ComeHome.ai Plans Pricing
  plan_count: 1
  slug: comehome-ai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: ComeHome.ai Rate Limits
  slug: comehome-ai-rate-limits
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 15.1
      score: 10.9
      weight: 0.15
    base: 19.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.04
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.1
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ComeHome.ai Domain Security
  slug: comehome-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: comehome-ai
tags:
- Company
- Moving
- Moving Cost Estimates
- Virtual Survey
- Computer Vision
- Lead Scoring
- Artificial Intelligence
- MCP
website: https://www.comehome.ai/
---
