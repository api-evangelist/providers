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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Convert PDF, DOCX, HTML, and URLs to clean markdown via REST endpoints.
  name: AgentMD API
  slug: agentmd-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/getagentmd-com/conformance/getagentmd-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getagentmd-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getagentmd-com/llms/getagentmd-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getagentmd-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getagentmd-com/hosts/getagentmd-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getagentmd-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getagentmd-com/vendors/getagentmd-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getagentmd-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getagentmd-com/security/getagentmd-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getagentmd-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getagentmd.com/
created: '2026-11-09'
description: AgentMD offers an agent‑native conversion API that turns PDFs, DOCX, HTML files, and web URLs into clean, LLM‑ready markdown. The service provides REST endpoints for document conversion, supports files up to 25 MB, and includes OCR for scanned PDFs on the roadmap. It features a free tier of 50 conversions per month and a pay‑per‑call pricing model, and can be accessed directly via HTTP or through an MCP server for seamless integration with AI agents.
layout: provider
modified: '2026-11-09'
name: AgentMD
nav: Providers
network: true
overview: AgentMD is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Conversion, Markdown, and Agents.
random_paper: 20
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 20.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.27
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 54.4
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 18.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getagentmd-com/getagentmd-com-2026-12-08T211937.png
security:
- kind: domain-security
  name: AgentMD Domain Security
  slug: getagentmd-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: getagentmd-com
tags:
- Company
- Conversion
- Markdown
- Agents
website: https://getagentmd.com/
---
