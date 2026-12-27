---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Automat Agentic Access
  operation_count: 1
  slug: automat-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://studio.runautomat.com
  baseurl_source: declared
  description: The extract API from Automat — 1 operation(s) for extract.
  name: Automat Extract API
  slug: automat-extract-api
artifact_total: 9
collections:
- collection_type: open
  name: extract API
  slug: open-automat-extract-api
common:
- group: other
  href: https://artifacts.apis.io/automat/overlays/automat-extract-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/automat-extract-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.runautomat.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.runautomat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.runautomat.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.runautomat.com/guides/getting-started/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.runautomat.com/api-reference
- group: agent
  href: https://artifacts.apis.io/automat/mcp/automat-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/automat-mcp.yml
- group: company
  title: ''
  type: Blog
  url: https://www.runautomat.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.runautomat.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.runautomat.com/terms-of-service
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.runautomat.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.runautomat.com/
- group: agent
  href: https://artifacts.apis.io/automat/llms/automat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/automat-llms.txt
- group: auth
  href: https://artifacts.apis.io/automat/authentication/automat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/automat-authentication.yml
- group: auth
  href: https://artifacts.apis.io/automat/security/automat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/automat-domain-security.yml
- group: design
  href: https://artifacts.apis.io/automat/conformance/automat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/automat-conformance.yml
- group: agent
  href: https://artifacts.apis.io/automat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/automat/terms/automat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/automat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/automat/compliance/automat-compliance.yml
  title: ''
  type: Attestations
  url: compliance/automat-compliance.yml
- group: other
  href: https://artifacts.apis.io/automat/eligibility/automat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/automat-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/automat/ai-preferences/automat-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/automat-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/automat/data-license/automat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/automat-data-license.yml
created: '2026-07-17'
description: Automat builds AI agents that operate computers the way people do, replacing legacy RPA tools like UiPath, Automation Anywhere, and Blue Prism with intelligent, self-healing managed automations. Founded in 2022 by ex-Google engineers, the platform combines UI-based AI agents (RPA using Computer Use), AI document extraction (IDP with vision language models), and API-based automations (iPaaS) into unified workflows delivered as a managed service. Automat exposes a REST Extract API (studio.runautomat.com) for pulling structured data from PDFs, images, and other documents against a configured extractor, plus a hosted MCP server for AI client integration. Used across banking, mortgage and lending, insurance, manufacturing, healthcare, and e-commerce operations, with SOC 2, GDPR, HIPAA, and ISO 27001 certification.
image: https://cdn.prod.website-files.com/690942210854e5c7d0b74b4e/690fc6fc0297c12536ccca4b_ab7962bb06ce21cd863411aefecd6599_Frame%20427322741.png
layout: provider
mcp_servers:
- description: Hosted MCP server published by Automat for AI client integration (Claude Code, Cursor, and other MCP clients). Advertised in the Automat documentation and llms.txt. Exposes the Automat documentation a
  name: Automat MCP Server
  slug: automat-docs
modified: '2026-07-18'
name: Automat
nav: Providers
network: true
overview: 'Automat publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Extract API. Tagged areas include Company, Enterprise Saas, Automation, RPA, and Document Extraction.


  The Automat catalog on APIs.io includes 1 Spectral governance ruleset.


  Automat''s developer surface includes documentation, getting-started guide, API reference, engineering blog, support, authentication, and 16 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Automat API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: automat-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.79
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 59.3
    developer_ergonomics: 57.6
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 41.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/automat/automat-2026-07-25T201833.png
security:
- kind: authentication
  name: Automat Authentication
  slug: automat-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Automat Domain Security
  slug: automat-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Automat Trust Center
  slug: automat-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 1
skills:
- name: Extract structured data from a document
  slug: automat-extract-document
  url: https://artifacts.apis.io/automat/skills/automat-extract-document.md
slug: automat
tags:
- Company
- Enterprise Saas
- Automation
- RPA
- Document Extraction
- Intelligent Document Processing
- iPaaS
- AI Agents
- Computer Use
- Document Processing
website: https://www.runautomat.com/
---
