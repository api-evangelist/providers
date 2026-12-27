---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PaperPorter provides AI‑assisted PDF form filling and related tools via an MCP server. Documentation is at https://paperporter.com/docs. No public machine‑readable contract was found.
  name: PaperPorter API
  slug: paperporter-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/paperporter-com/authentication/paperporter-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paperporter-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/paperporter-com/llms/paperporter-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paperporter-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/paperporter-com/well-known/paperporter-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paperporter-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/paperporter-com/hosts/paperporter-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paperporter-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/paperporter-com/vendors/paperporter-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paperporter-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paperporter.com/terms
- group: operate
  title: ''
  type: Support
  url: https://paperporter.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paperporter.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://paperporter.com/docs
- group: company
  title: ''
  type: Blog
  url: https://paperporter.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://paperporter.com/docs/claude
- group: auth
  href: https://artifacts.apis.io/paperporter-com/security/paperporter-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paperporter-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paperporter.com/
coverage:
  checked: '2026-11-20'
  detail: Docs are public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be retrieved despite probing known locations.
  evidence:
  - status: 200
    url: https://paperporter.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: PaperPorter is an AI‑powered service that helps users fill out official permit application PDFs correctly the first time. It offers a library of city‑specific forms for building, food‑truck, sign, and other permits, plus free PDF tools (PNG‑to‑PDF, OCR, splitting, rotating, etc.). Users can connect their AI assistants (Claude, ChatGPT) via an MCP server to automatically answer form questions and generate completed PDFs, while keeping data private.
image: https://paperporter.com/og/paperporter.png
layout: provider
modified: '2026-11-20'
name: PaperPorter
nav: Providers
network: true
overview: 'PaperPorter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Permits, PDF Tools, AI Assistant, Building Permits, and Food truck permits.


  PaperPorter''s developer surface includes authentication, support, documentation, engineering blog, getting-started guide, and 8 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 17.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.33
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PaperPorter Authentication
  slug: paperporter-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PaperPorter Domain Security
  slug: paperporter-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: paperporter-com
tags:
- Permits
- PDF Tools
- AI Assistant
- Building Permits
- Food truck permits
- MCP
website: https://paperporter.com/
---
