---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Generates a Lovable application from a shareable URL or prompt. Programmatic entry point for creating apps and sharing links without revealing implementation details. Early release; more endpoints pla
  name: Lovable Build with URL API
  slug: build-with-url
- description: Model Context Protocol server at https://mcp.lovable.dev. Allows AI clients (Claude Desktop, Cursor, etc.) to create and manage Lovable projects through natural-language MCP tool calls.
  name: Lovable MCP Server (Research Preview)
  slug: mcp
artifact_total: 9
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://lovable.dev/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/lovable/security/lovable-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lovable-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lovable/security/lovable-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lovable-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lovable/security/lovable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lovable-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lovablelabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lovable-dev
- group: company
  title: ''
  type: Website
  url: https://lovable.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lovable.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://lovable.dev/pricing
- group: commercial
  href: https://artifacts.apis.io/lovable/plans/lovable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lovable-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lovable/rate-limits/lovable-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lovable-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lovable/finops/lovable-finops.yml
  title: ''
  type: FinOps
  url: finops/lovable-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://lovable.dev/partners
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.lovable.dev/llms.txt
- group: other
  href: https://artifacts.apis.io/lovable/compliance/lovable-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lovable-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lovablelabs/mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lovablelabs/lovable-cursor-plugin
created: '2026-05-08'
description: 'Lovable is an AI app builder that generates full-stack web applications from natural- language prompts, with live preview, GitHub sync, and Supabase / Firebase integration. Lovable''s developer-facing surface is in early release: the "Build with URL" API generates apps from a shareable URL, and the Lovable MCP Server lets AI clients (Claude Desktop, Cursor) manage Lovable projects via Model Context Protocol.'
finops:
- has_sources: true
  method: generated
  name: Lovable Finops
  primary_unit: ''
  service_category: AI
  slug: lovable-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lovable.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.lovable.dev over HTTP.
  name: Lovable MCP Server
  slug: lovable
modified: '2026-10-06'
name: Lovable
nav: Providers
network: true
overview: 'Lovable is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, No-Code, App Builder, Web Development, and Generative.


  Lovable''s developer surface includes documentation, pricing, and 15 more developer resources.'
plans:
- name: Lovable Plans Pricing
  plan_count: 1
  slug: lovable-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Lovable Rate Limits
  slug: lovable-rate-limits
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 16.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.96
  coverage:
    artifact_dirs: 13
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 66.7
    operational_transparency: 19.0
  previous_composite: 18.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lovable/lovable-2026-06-20T184733.png
security:
- kind: domain-security
  name: Lovable Domain Security
  slug: lovable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lovable Vulnerability Disclosure
  slug: lovable-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Lovable Trust Center
  slug: lovable-trust-center
  summary_line: SOC 2, GDPR
slug: lovable
tags:
- Artificial Intelligence
- No-Code
- App Builder
- Web Development
- Generative
- MCP
website: https://lovable.dev/
---
