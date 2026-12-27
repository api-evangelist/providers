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
  band: agent-ready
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
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Rasterly Agentic Access
  operation_count: 8
  slug: rasterly-dev-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.rasterly.dev
  baseurl_source: declared
  description: Issue API keys. Remaining quota is returned on every render as the x-quota-remaining response header.
  name: Rasterly Keys API
  slug: rasterly-dev-keys-api
- baseURL: https://api.rasterly.dev
  baseurl_source: declared
  description: Verify signed provenance receipts (free, keyless).
  name: Rasterly Provenance API
  slug: rasterly-dev-provenance-api
- baseURL: https://api.rasterly.dev
  baseurl_source: declared
  description: Turn a URL into an image, PDF, Markdown or JSON.
  name: Rasterly Render API
  slug: rasterly-dev-render-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/rasterly-dev/agentic-access/rasterly-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rasterly-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rasterly-dev/plans/rasterly-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rasterly-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rasterly-dev/rules/rasterly-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/rasterly-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/rasterly-dev/vocabulary/rasterly-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rasterly-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rasterly-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rasterly-dev/conventions/rasterly-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rasterly-dev-conventions.yml
- group: operate
  href: https://artifacts.apis.io/rasterly-dev/lifecycle/rasterly-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/rasterly-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rasterly-dev/lifecycle/rasterly-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rasterly-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rasterly-dev/errors/rasterly-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rasterly-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rasterly-dev/conformance/rasterly-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rasterly-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/rasterly-dev/overlays/rasterly-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rasterly-dev-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/rasterly-dev/mcp/rasterly-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/rasterly-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rasterly-dev/mcp/rasterly-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rasterly-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/rasterly-dev/hosts/rasterly-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rasterly-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/rasterly-dev/integrations/rasterly-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rasterly-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rasterly-dev/vendors/rasterly-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rasterly-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/rasterly-dev/packages/rasterly-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/rasterly-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/rasterly-dev/packages/rasterly-dev-packages.yml
  title: ''
  type: Packages
  url: packages/rasterly-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/rasterly-dev/authentication/rasterly-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rasterly-dev-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://rasterly.dev/
- group: auth
  href: https://artifacts.apis.io/rasterly-dev/security/rasterly-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rasterly-dev-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rasterly.dev/toolkit
- group: docs
  title: ''
  type: Documentation
  url: https://rasterly.dev/toolkit#code
- group: commercial
  title: ''
  type: Pricing
  url: https://rasterly.dev/toolkit#pricing
- group: start
  title: ''
  type: SignUp
  url: https://rasterly.dev/toolkit#get-key
- group: operate
  title: ''
  type: StatusPage
  url: https://rasterly.dev/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rasterly.dev/legal#terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rasterly.dev/legal#privacy
- group: operate
  title: ''
  type: Support
  url: mailto:hello@rasterly.dev
created: '2026-12-24'
description: 'Rasterly (rasterly.dev, operated from Georgia) builds small, focused products. Its main developer product is the Rasterly API, a web toolkit for AI agents: one HTTP API, authenticated with an X-Api-Key header, that renders and reads any URL. It takes screenshots (PNG, JPEG, PDF, GIF, MP4), turns HTML or URLs into PDFs, converts pages to clean LLM-ready Markdown, extracts structured JSON, crawls sites for RAG, monitors pages for changes with webhooks, and renders HTML templates into documents. Rasterly also sells compliance checks for advice firms and done-for-you fixes for e-commerce and SaaS teams. Billing goes through Paddle as Merchant of Record.'
image: https://rasterly.dev/og.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 5 tools listed.
  name: Rasterly MCP Server
  slug: rasterly
modified: '2026-12-24'
name: Rasterly
nav: Providers
network: true
overview: 'Rasterly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Keys API, Provenance API, and Render API. Tagged areas include Company, Screenshots, PDF Generation, Web Scraping, and Markdown.


  The Rasterly catalog on APIs.io includes 1 Spectral governance ruleset.


  Rasterly''s developer surface includes authentication, documentation, pricing, signup flow, support, and 24 more developer resources.'
plans:
- name: Rasterly Plans Pricing
  plan_count: 4
  slug: rasterly-dev-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Rasterly Rate Limits
  slug: rasterly-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Rasterly API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: rasterly-dev-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.08
  coverage:
    artifact_dirs: 22
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.4
    developer_ergonomics: 43.6
    discoverability: 65.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rasterly Authentication
  slug: rasterly-dev-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Rasterly Domain Security
  slug: rasterly-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: capture-a-page-as-image-or-pdf
  slug: rasterly-dev-capture-a-page-as-image-or-pdf
  url: https://artifacts.apis.io/rasterly-dev/skills/rasterly-dev-capture-a-page-as-image-or-pdf.md
- name: crawl-a-site-for-rag
  slug: rasterly-dev-crawl-a-site-for-rag
  url: https://artifacts.apis.io/rasterly-dev/skills/rasterly-dev-crawl-a-site-for-rag.md
- name: read-a-web-page-for-an-llm
  slug: rasterly-dev-read-a-web-page-for-an-llm
  url: https://artifacts.apis.io/rasterly-dev/skills/rasterly-dev-read-a-web-page-for-an-llm.md
- name: rasterly-dev-render-url
  slug: rasterly-dev-render-url
  url: https://artifacts.apis.io/rasterly-dev/skills/rasterly-dev-render-url.md
slug: rasterly-dev
tags:
- Company
- Screenshots
- PDF Generation
- Web Scraping
- Markdown
- AI Agents
- Web Crawling
- Data Extraction
website: https://rasterly.dev/
---
