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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP server for AnimateMyTravel Studio enabling animated map video creation via streamable HTTP, no authentication.
  name: AnimateMyTravel Studio MCP
  slug: animatemytravel-studio-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/animatemytravel-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/animatemytravel-com/llms/animatemytravel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/animatemytravel-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/animatemytravel-com/mcp/animatemytravel-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/animatemytravel-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/animatemytravel-com/hosts/animatemytravel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/animatemytravel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/animatemytravel-com/vendors/animatemytravel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/animatemytravel-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/animatemytravel-com/security/animatemytravel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/animatemytravel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://animatemytravel.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.animatemytravel.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.animatemytravel.com/en/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://www.animatemytravel.com/en/create
- group: operate
  title: ''
  type: Support
  url: https://www.animatemytravel.com/en#faq
- group: docs
  title: ''
  type: Documentation
  url: https://www.animatemytravel.com/en
- group: commercial
  href: https://artifacts.apis.io/animatemytravel-com/terms/animatemytravel-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/animatemytravel-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/animatemytravel-com/privacy/animatemytravel-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/animatemytravel-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/animatemytravel-com/eligibility/animatemytravel-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/animatemytravel-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/animatemytravel-com/ai-preferences/animatemytravel-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/animatemytravel-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/animatemytravel-com/data-license/animatemytravel-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/animatemytravel-com-data-license.yml
created: '2026-11-01'
description: AnimateMyTravel is a free web‑based tool that lets users create animated travel route videos and map visualizations directly in the browser. Leveraging AI assistants such as ChatGPT, Claude or Gemini, users can describe a trip, a historical campaign, a wildfire or any dataset and the service builds a customizable map animation that can be edited, exported to MP4 or WebM up to 4K, and shared without requiring an account or watermark. The platform offers quick‑route creation, AI‑driven suggestions, and a library of example guides covering history, nature, travel and data‑driven stories. It is operated by the AnimateMyTravel team and is hosted at animatemytravel.com.
image: https://www.animatemytravel.com/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.animatemytravel.com.
  name: AnimateMyTravel MCP Server
  slug: animatemytravel-com-mcp-yml
modified: '2026-11-01'
name: AnimateMyTravel
nav: Providers
network: true
overview: 'AnimateMyTravel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Animation, Artificial Intelligence, Video, and Mapping.


  AnimateMyTravel''s developer surface includes getting-started guide, support, documentation, and 14 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 20.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.35
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.3
  provenance:
    mcp: first-party
    skills: unknown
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
screenshot: https://apis.io/screenshots/animatemytravel-com/animatemytravel-com-2026-12-08T192254.png
security:
- kind: domain-security
  name: AnimateMyTravel Domain Security
  slug: animatemytravel-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: animatemytravel-com
tags:
- Travel
- Animation
- Artificial Intelligence
- Video
- Mapping
website: https://animatemytravel.com/
---
