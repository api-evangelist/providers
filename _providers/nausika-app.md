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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Marine data MCP server providing forecasts, tides, geocoding for AI assistants.
  name: Nausika MCP
  slug: nausika-mcp
- baseURL: https://mcp.nausika.app
  baseurl_source: declared
  description: 'Nausika API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Nausika API
  slug: nausika-app-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/nausika-app/rules/nausika-app-rules.yml
  title: ''
  type: Spectral
  url: rules/nausika-app-rules.yml
- group: design
  href: https://artifacts.apis.io/nausika-app/json-ld/nausika-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nausika-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/nausika-app/vocabulary/nausika-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nausika-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nausika-app/data-model/nausika-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nausika-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/nausika-app/conformance/nausika-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nausika-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nausika-app/llms/nausika-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nausika-app-llms.txt
- group: other
  href: https://artifacts.apis.io/nausika-app/a2a/nausika-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nausika-app-a2a.yml
- group: auth
  href: https://artifacts.apis.io/nausika-app/well-known/nausika-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nausika-app-security.txt
- group: agent
  href: https://artifacts.apis.io/nausika-app/well-known/nausika-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nausika-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/nausika-app/hosts/nausika-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nausika-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/nausika-app/vendors/nausika-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nausika-app-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://nausika.app/support
- group: auth
  title: ''
  type: Security
  url: https://nausika.app/security
- group: operate
  title: ''
  type: Roadmap
  url: https://nausika.app/roadmap
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/andreadicagno
- group: auth
  href: https://artifacts.apis.io/nausika-app/security/nausika-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nausika-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nausika-app/security/nausika-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nausika-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nausika.app/
- group: docs
  title: ''
  type: Documentation
  url: https://nausika.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://nausika.app/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://nausika.app/docs#getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://nausika.app/#pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nausika.app/#privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nausika.app/terms
coverage:
  checked: '2026-11-19'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or gRPC specs were found.
  evidence:
  - status: 404
    url: https://mcp.nausika.app/openapi.json
  - status: 404
    url: https://mcp.nausika.app/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Nausika provides real maritime data for AI assistants and sea routing, offering marine forecasts, tide information, curated sailing spots across four sea areas from the Mediterranean to South-East Asia. Their platform enables five‑minute setup to integrate sea‑aware routing and nautical data into applications, supporting developers building sailing, boating, and nautical AI solutions.
image: https://nausika.app/og/default.png
json_schemas:
- name: PostRequest
  property_count: 4
  slug: nausika-app-post-request
jsonld:
- class_count: 1
  name: Nausika App Context
  property_count: 4
  slug: nausika-app-context
layout: provider
modified: '2026-11-19'
name: Nausika
nav: Providers
network: true
overview: 'Nausika is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Maritime, Artificial Intelligence, Data, Navigation, and Software-as-a-Service.


  The Nausika catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nausika''s developer surface includes support, documentation, API reference, getting-started guide, pricing, and 19 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Nausika API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: nausika-app-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 30.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.13
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 19.9
    developer_ergonomics: 32.6
    discoverability: 83.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nausika Domain Security
  slug: nausika-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Nausika Vulnerability Disclosure
  slug: nausika-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nausika-app
tags:
- Maritime
- Artificial Intelligence
- Data
- Navigation
- Software-as-a-Service
website: https://nausika.app/
---
