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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 4.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Rosetta Agentic Access
  operation_count: 6
  slug: rosettafolio-com-agentic-access
  summary_line: 6 operations · 5 acting
api_count: 1
apis:
- description: PDF extraction API for digital documents. Parse to markdown, extract structured fields, split sections, and ask questions.
  name: Rosetta PDF API
  slug: rosetta-pdf-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/rosettafolio-com/agentic-access/rosettafolio-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rosettafolio-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rosettafolio-com/rules/rosettafolio-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rosettafolio-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rosettafolio-com/vocabulary/rosettafolio-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rosettafolio-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rosettafolio-com/errors/rosettafolio-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rosettafolio-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rosettafolio-com/conformance/rosettafolio-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rosettafolio-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rosettafolio-com/llms/rosettafolio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rosettafolio-com-llms.txt
- group: other
  href: https://artifacts.apis.io/rosettafolio-com/hosts/rosettafolio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rosettafolio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rosettafolio-com/vendors/rosettafolio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rosettafolio-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rosettafolio-com/authentication/rosettafolio-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rosettafolio-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rosettafolio-com/security/rosettafolio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rosettafolio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rosettafolio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rosettafolio.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://rosettafolio.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://rosettafolio.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rosettafolio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rosettafolio.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://rosettafolio.com/openapi.json
  - status: 401
    url: https://rosettafolio.com/api/mcp
  - status: 200
    url: https://rosettafolio.com/
  reason: partner-login
  state: gated
created: '2026-11-23'
description: Rosetta provides a PDF MCP (Machine-Readable Content Processor) and REST API that enables developers to parse, extract, split, and ask questions of digital PDFs. Targeted at AI agents such as Cursor and Claude, the service focuses on text-layer PDFs only, without OCR or chat capabilities. It offers remote MCP endpoints and a straightforward REST interface for integration into backend pipelines.
image: https://rosettafolio.com/og.png
layout: provider
modified: '2026-11-23'
name: Rosetta
nav: Providers
network: true
overview: 'Rosetta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include PDF, Artificial Intelligence, MCP, REST, and Content-Processing.


  The Rosetta catalog on APIs.io includes 1 Spectral governance ruleset.


  Rosetta''s developer surface includes authentication, documentation, API reference, pricing, and 12 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Rosetta API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: rosettafolio-com-rules
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 17.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.72
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 16.7
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Rosetta Authentication
  slug: rosettafolio-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Rosetta Domain Security
  slug: rosettafolio-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: rosettafolio-com
tags:
- PDF
- Artificial Intelligence
- MCP
- REST
- Content-Processing
- Company
website: https://rosettafolio.com/
---
