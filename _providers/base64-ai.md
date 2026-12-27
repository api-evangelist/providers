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
    agent_skills: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Base64.ai provides a REST API for document intelligence, extracting structured data from PDFs, images, DOCX and more.
  name: Base64 API
  slug: base64-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/base64-ai/vendors/base64-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/base64-ai-vendors.yml
- group: agent
  href: https://artifacts.apis.io/base64-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://base64.ai/compliance
- group: agent
  href: https://artifacts.apis.io/base64-ai/llms/base64-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/base64-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/base64-ai/mcp/base64-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/base64-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/base64-ai/well-known/base64-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/base64-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/base64-ai/hosts/base64-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/base64-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://base64.ai/terms-of-service/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.base64.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://base64.ai/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://base64.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/base64ai
- group: start
  title: ''
  type: GettingStarted
  url: https://help.base64.ai/kb/guide/en/quick-start-guide-Mqv8bjXH6P/Steps/1776148
- group: auth
  href: https://artifacts.apis.io/base64-ai/security/base64-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/base64-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/base64-ai/security/base64-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/base64-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://base64.ai
- group: docs
  title: ''
  type: Documentation
  url: https://base64.ai/platform/integrations/
- group: docs
  title: ''
  type: APIReference
  url: https://apidoc.base64.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://base64.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://base64.ai/support
- group: company
  title: ''
  type: Blog
  url: https://base64.ai/resources/?_sft_resource-type=blog
created: '2026-11-29'
description: Base64.ai provides AI‑powered document intelligence, offering a REST API that extracts structured data from PDFs, images, DOCX and many other formats. The platform supports pre‑trained models for industries such as insurance, finance, healthcare and logistics, and also lets customers build custom models. It emphasizes enterprise‑grade security and compliance (ISO 27001, SOC 2, HIPAA, GDPR) and offers flexible pricing for scaling workloads. Users can access the service via a simple HTTP endpoint, integrate with RPA tools, or use no‑code connectors, making document automation accessible to developers and business teams alike.
image: https://base64.ai/wp-content/uploads/2026/10/base64-document-workflow-hero-v6-transparent.webp
layout: provider
mcp_servers:
- description: Remote MCP server at api.base64.ai.
  name: Base64.ai MCP Server
  slug: base64-ai-mcp-yml
modified: '2026-11-29'
name: Base64.ai
nav: Providers
network: true
overview: 'Base64.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Document Intelligence, Enterprise, Compliance, and Automation.


  Base64.ai''s developer surface includes getting-started guide, documentation, API reference, pricing, support, engineering blog, and 15 more developer resources.'
random_paper: 4
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 27.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.19
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 66.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.2
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Base64.ai Domain Security
  slug: base64-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Base64.ai Trust Center
  slug: base64-ai-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: base64-ai
tags:
- Artificial Intelligence
- Document Intelligence
- Enterprise
- Compliance
- Automation
website: https://base64.ai
---
