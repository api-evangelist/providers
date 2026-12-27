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
  band: human-only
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides small, self‑hosted tools for developers building AI‑agent applications.
  name: Comiza Lighting API
  slug: comiza-lighting-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/comiza-lighting/llms/comiza-lighting-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comiza-lighting-llms.txt
- group: agent
  href: https://artifacts.apis.io/comiza-lighting/mcp/comiza-lighting-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/comiza-lighting-mcp.yml
- group: other
  href: https://artifacts.apis.io/comiza-lighting/hosts/comiza-lighting-hosts.yml
  title: ''
  type: Hosts
  url: hosts/comiza-lighting-hosts.yml
- group: auth
  href: https://artifacts.apis.io/comiza-lighting/security/comiza-lighting-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comiza-lighting-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://comiza.lighting/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://comiza.lighting/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://comiza.lighting/terms/
- group: commercial
  href: https://artifacts.apis.io/comiza-lighting/terms/comiza-lighting-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/comiza-lighting-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/comiza-lighting/privacy/comiza-lighting-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comiza-lighting-privacy-policy.yml
created: '2026-10-29'
description: comiza.lighting provides small, self‑hosted tools for developers building AI‑agent applications. The site offers utilities to check whether AI assistants can read a website, to give agents a public URL for receiving webhooks, and to verify that a crawler visit was genuine. Operated by a single individual on one server, the project emphasizes simplicity, privacy, and transparency for the agentic web ecosystem.
image: https://comiza.lighting/banners/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at comiza.lighting.
  name: comiza-lighting MCP Server
  slug: comiza-lighting-mcp-yml
modified: '2026-10-29'
name: comiza-lighting
nav: Providers
network: true
overview: comiza-lighting is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Tools, Webhook, and Automation.
random_paper: 22
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.69
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/comiza-lighting/comiza-lighting-2026-11-03T124922.png
security:
- kind: domain-security
  name: comiza-lighting Domain Security
  slug: comiza-lighting-domain-security
  summary_line: TLSv1.3 · DMARC
slug: comiza-lighting
tags:
- Company
- Artificial Intelligence
- Tools
- Webhook
- Automation
- Self-Hosted
website: https://comiza.lighting/
---
