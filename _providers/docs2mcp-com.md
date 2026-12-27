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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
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
    mcp_server: false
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
    rate_limit_signal: documented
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
- description: Hosted MCP server that stores uploaded documents and provides searchable AI-powered access via a streamable HTTP endpoint.
  name: docs2mcp MCP API
  slug: docs2mcp-mcp-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/docs2mcp-com/plans/docs2mcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docs2mcp-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/docs2mcp-com/authentication/docs2mcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/docs2mcp-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/docs2mcp-com/conformance/docs2mcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docs2mcp-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/docs2mcp-com/hosts/docs2mcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/docs2mcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/docs2mcp-com/vendors/docs2mcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/docs2mcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs2mcp.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://app.docs2mcp.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs2mcp.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://docs2mcp.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.docs2mcp.com/login/
- group: docs
  title: ''
  type: Documentation
  url: https://docs2mcp.com/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/docs2mcp
- group: auth
  href: https://artifacts.apis.io/docs2mcp-com/security/docs2mcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docs2mcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docs2mcp.com/
- group: commercial
  href: https://artifacts.apis.io/docs2mcp-com/terms/docs2mcp-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/docs2mcp-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/docs2mcp-com/privacy/docs2mcp-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/docs2mcp-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/docs2mcp-com/eligibility/docs2mcp-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/docs2mcp-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/docs2mcp-com/ai-preferences/docs2mcp-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/docs2mcp-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/docs2mcp-com/data-license/docs2mcp-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/docs2mcp-com-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: Public documentation is available but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be retrieved.
  evidence:
  - status: 403
    url: https://api.docs2mcp.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: docs2mcp provides a custom deployment that turns your documents into a Model Context Protocol (MCP) server, enabling AI assistants such as Claude, ChatGPT, Perplexity, Gemini, Cursor, and Copilot Studio to query your own PDFs, Word files, spreadsheets, presentations, CSVs and images. It offers full source attribution by linking each AI answer back to the exact sentence, table row, or figure in the original document. Users can upload documents once and reuse them across unlimited sessions, with no file limits, and benefit from automatic indexing, chunking and embedding for searchable knowledge bases.
image: https://docs2mcp.com/logo.svg
layout: provider
modified: '2026-10-30'
name: docs2mcp-com
nav: Providers
network: true
overview: 'docs2mcp-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Document Management, MCP, Integration, and Cloud.


  docs2mcp-com''s developer surface includes authentication, support, pricing, documentation, and 15 more developer resources.'
plans:
- name: docs2mcp-com Plans Pricing
  plan_count: 5
  slug: docs2mcp-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: docs2mcp-com Rate Limits
  slug: docs2mcp-com-rate-limits
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 29.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.35
  coverage:
    artifact_dirs: 27
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/docs2mcp-com/docs2mcp-com-2026-11-03T130846.png
security:
- kind: authentication
  name: docs2mcp-com Authentication
  slug: docs2mcp-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: docs2mcp-com Domain Security
  slug: docs2mcp-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: docs2mcp-com
tags:
- Artificial Intelligence
- Document Management
- MCP
- Integration
- Cloud
website: https://docs2mcp.com/
---
