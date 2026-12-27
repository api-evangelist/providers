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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://clarity.ai/research-and-insights/feed/
- group: auth
  href: https://artifacts.apis.io/clarity-ai/security/clarity-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clarity-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clarity.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.clarity.ai/
- group: company
  title: ''
  type: Blog
  url: https://clarity.ai/research-and-insights/
- group: operate
  title: ''
  type: Support
  url: https://clarity.ai/contact/
- group: start
  title: ''
  type: Login
  url: https://go.clarity.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clarity.ai/website-privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clarity.ai/services-terms-and-conditions/
- group: agent
  href: https://artifacts.apis.io/clarity-ai/llms/clarity-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clarity-ai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/clarity-ai/terms/clarity-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clarity-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clarity-ai/compliance/clarity-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/clarity-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/clarity-ai/eligibility/clarity-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clarity-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clarity-ai/ai-preferences/clarity-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clarity-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clarity-ai/data-license/clarity-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clarity-ai-data-license.yml
created: '2026-07-17'
description: Clarity AI is a sustainability technology and fintech company that provides AI-powered extra-financial intelligence for financial decision-making. Its platform delivers ESG risk ratings, climate and physical-risk analytics, regulatory-compliance reporting (EU Taxonomy, SFDR, MiFID II, ESMA fund naming, Pillar 3), impact and UN SDG alignment, and retail-banking climate engagement tools. Clarity AI reports coverage of 300K+ listed and private companies, 450K+ funds, and 400+ sovereigns, and serves asset managers, asset owners, banks, wealth managers, and corporates. The company exposes its data through a web application, data feeds, APIs, and emerging AI agent / MCP integrations, though its developer surface is gated behind an enterprise platform login rather than a public developer portal. Clarity AI is a portfolio company of the SoftBank Vision Fund. This profile is maintained in the API Evangelist network.
image: https://clarity.ai/wp-content/uploads/2025/03/clarity-logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.clarity.ai over HTTP.
  name: Clarity AI MCP Server
  slug: clarity-ai
modified: '2026-10-06'
name: Clarity AI
nav: Providers
network: true
overview: 'Clarity AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Sustainability, ESG, and Climate.


  Clarity AI''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 17.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.89
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 16.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clarity-ai/clarity-ai-2026-07-25T205509.png
security:
- kind: domain-security
  name: Clarity AI Domain Security
  slug: clarity-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: clarity-ai
tags:
- Company
- Enterprise
- Sustainability
- ESG
- Climate
- Fintech
- Regulatory Compliance
- Data
website: https://clarity.ai/
---
