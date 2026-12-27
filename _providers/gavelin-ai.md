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
  band: human-only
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/gavelin-ai/authentication/gavelin-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gavelin-ai-authentication.yml
- group: other
  href: https://artifacts.apis.io/gavelin-ai/hosts/gavelin-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gavelin-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/gavelin-ai/vendors/gavelin-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gavelin-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gavelin.ai/terms
- group: start
  title: ''
  type: SignUp
  url: https://gavelin.ai/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gavelin.ai/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://gavelin.ai/developers
- group: auth
  href: https://artifacts.apis.io/gavelin-ai/security/gavelin-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gavelin-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gavelin.ai/
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI spec found; the developer portal renders HTML via JavaScript without machine‑readable contracts.
  evidence:
  - status: 404
    url: https://gavelin.ai/openopenapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Gavelin.ai provides a public archive of searchable state legislative hearing transcripts, linking speaker-attributed text with bill records across all 50 US states. The service offers free search and an MCP API for AI tools to access the data.
image: https://gavelin.ai/og-image.png
layout: provider
modified: '2026-11-09'
name: Gavelin.ai
nav: Providers
network: true
overview: 'Gavelin.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Data, Transcripts, Search, and OpenAPI.


  Gavelin.ai''s developer surface includes authentication, signup flow, getting-started guide, and 6 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 13.3
      score: 16.3
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.47
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gavelin-ai/gavelin-ai-2026-12-08T211440.png
security:
- kind: authentication
  name: Gavelin.ai Authentication
  slug: gavelin-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Gavelin.ai Domain Security
  slug: gavelin-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gavelin-ai
tags:
- Government
- Data
- Transcripts
- Search
- OpenAPI
website: https://gavelin.ai/
---
