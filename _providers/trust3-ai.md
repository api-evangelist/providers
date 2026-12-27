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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Trust3 API server is the public AI Governance API edge of the Trust3 control plane. AI Assets Collectors running in the customer data plane authenticate every request with a Trust3 API key (AI_GOV
  name: Trust3 AI Governance API
  slug: trust3-ai-governance-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://trust3.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trust3ai.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trust3ai.com/get-started/quick-start.html
- group: company
  title: ''
  type: Blog
  url: https://trust3.ai/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://trust3.ai/feed/
- group: start
  title: ''
  type: Login
  url: https://na.trust3ai.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trust3.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trust3.ai/privacy-policy/
- group: operate
  title: ''
  type: FAQ
  url: https://trust3.ai/faq/
- group: operate
  title: Support portal (Privacera Zendesk) - or support@trust3ai.com
  type: Support
  url: https://privacera.zendesk.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/privacera
- group: agent
  href: https://artifacts.apis.io/trust3-ai/mcp/trust3-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trust3-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/trust3-ai/packages/trust3-ai-packages.yml
  title: ''
  type: Packages
  url: packages/trust3-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/trust3-ai/packages/trust3-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/trust3-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/trust3-ai/authentication/trust3-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trust3-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/trust3-ai/changelog/trust3-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trust3-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/trust3-ai/lifecycle/trust3-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trust3-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trust3-ai/conformance/trust3-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trust3-ai-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://privacera.com/trust-center/
- group: auth
  href: https://artifacts.apis.io/trust3-ai/security/trust3-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trust3-ai-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/trust3-ai/llms/trust3-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trust3-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/trust3-ai/security/trust3-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trust3-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/trust3-ai/terms/trust3-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trust3-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trust3-ai/privacy/trust3-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trust3-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trust3-ai/compliance/trust3-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/trust3-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/trust3-ai/eligibility/trust3-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trust3-ai-eligibility.yml
created: '2026-07-17'
description: 'Trust3 AI is the agent-first trust layer for the enterprise, founded by the creators of Apache Ranger and Apache Atlas (the team behind Privacera). The platform discovers every AI agent running across platforms like Databricks and Microsoft Copilot Studio, scores each one with a 1.0-10.0 Trust Score, evaluates agents against policy packs for NERC CIP, the EU AI Act, FERC, and internal AI governance, and gates new agents through structured approval workflows - with MCP and A2A protocol-layer security and the GIA governance assistant built in. Programmatic access uses scoped API keys: AI Assets Collectors authenticate to the Trust3 API server with a Trust3 API key, and external AI clients connect to the hosted MCP server at api.na.trust3ai.com/mcp with an MCP (read) scoped key. Backed by Insight Partners, Sapphire Ventures, Battery Ventures, Accel, Cervin Ventures, and Point72 Ventures ($63.5M raised).'
image: https://trust3.ai/wp-content/uploads/2026/05/cropped-T3-mark_indigo-1-192x192.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.na.trust3ai.com over HTTP.
  name: Trust3 AI MCP Server
  slug: trust3ai-mcp-server
modified: '2026-07-21'
name: Trust3 AI
nav: Providers
network: true
overview: 'Trust3 AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Governance, AI Agents, and Agent Security.


  Trust3 AI''s developer surface includes documentation, getting-started guide, engineering blog, FAQ, support, authentication, changelog, and 19 more developer resources.'
random_paper: 36
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 32.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.5
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 33.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trust3-ai/trust3-ai-2026-09-02T164416.png
security:
- kind: authentication
  name: Trust3 AI Authentication
  slug: trust3-ai-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Trust3 AI Domain Security
  slug: trust3-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Trust3 AI Trust Center
  slug: trust3-ai-trust-center
  summary_line: SOC 2 Type II
slug: trust3-ai
tags:
- Company
- Artificial Intelligence
- AI Governance
- AI Agents
- Agent Security
- MCP Security
- Data Governance
- Compliance
- Observability
- Access Control
website: https://trust3.ai/
---
