---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: filedone's remote MCP (Model Context Protocol) server over Streamable HTTP lets AI assistants use filedone's PDF and image tools (merge, split, compress, convert, OCR, extract tables, translate, remov
  name: filedone MCP
  slug: filedone-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/filedone-ai/rate-limits/filedone-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/filedone-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/filedone-ai/plans/filedone-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filedone-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/filedone-ai/conventions/filedone-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/filedone-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/filedone-ai/sandbox/filedone-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/filedone-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/filedone-ai/authentication/filedone-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filedone-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/filedone-ai/scopes/filedone-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/filedone-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/filedone-ai/lifecycle/filedone-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/filedone-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/filedone-ai/lifecycle/filedone-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/filedone-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/filedone-ai/conformance/filedone-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filedone-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/filedone-ai/llms/filedone-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/filedone-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/filedone-ai/well-known/filedone-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/filedone-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/filedone-ai/hosts/filedone-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/filedone-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/filedone-ai/vendors/filedone-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/filedone-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/filedone-ai/security/filedone-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filedone-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://filedone.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://filedone.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://filedone.ai/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://filedone.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://filedone.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://filedone.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://filedone.ai/privacy
created: '2026-11-07'
description: 'filedone is a browser-based toolbox for editing PDFs, scans and images, with a mix of free in-browser utilities and paid AI tools (edit PDF text, extract tables, convert, compress, merge, sign, translate, headshots, and more). Operated by Sarmad Bashir Zargar as a sole proprietorship, filedone emphasises privacy: uploaded files are scheduled for deletion two hours after upload and are not used to train AI models. The service exposes a developer surface for use with AI assistants via MCP.'
image: https://filedone.ai/og.png
layout: provider
mcp_servers:
- description: ''
  name: filedone MCP Server
  slug: mcp
modified: '2026-11-07'
name: filedone
nav: Providers
network: true
overview: 'filedone is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include PDF, Image Processing, Document Conversion, OCR, and AI Tools.


  filedone''s developer surface includes sandbox, authentication, documentation, pricing, support, and 16 more developer resources.'
plans:
- name: filedone Plans Pricing
  plan_count: 6
  slug: filedone-ai-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 4
  name: filedone Rate Limits
  slug: filedone-ai-rate-limits
scopes:
- name: filedone Scopes
  scope_count: 2
  slug: filedone-ai-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 32.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.86
  coverage:
    artifact_dirs: 16
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 34.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: filedone Authentication
  slug: filedone-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: filedone Domain Security
  slug: filedone-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: filedone-ai
tags:
- PDF
- Image Processing
- Document Conversion
- OCR
- AI Tools
- File Compression
- MCP
- Productivity
website: https://filedone.ai/
---
