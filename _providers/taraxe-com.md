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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developer documentation for Taraxe's AI assistant platform, covering MCP integration and available endpoints.
  name: Taraxe API
  slug: taraxe-api
- baseURL: https://www.taraxe.com
  baseurl_source: declared
  description: Taraxe API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Taraxe API
  slug: taraxe-com-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/taraxe-com/rules/taraxe-com-rules.yml
  title: ''
  type: Spectral
  url: rules/taraxe-com-rules.yml
- group: design
  href: https://artifacts.apis.io/taraxe-com/json-ld/taraxe-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taraxe-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/taraxe-com/vocabulary/taraxe-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taraxe-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/taraxe-com/data-model/taraxe-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taraxe-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/taraxe-com/security/taraxe-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/taraxe-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/taraxe-com/conformance/taraxe-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taraxe-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/taraxe-com/llms/taraxe-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taraxe-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/taraxe-com/mcp/taraxe-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/taraxe-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/taraxe-com/well-known/taraxe-com-taraxe-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taraxe-com-taraxe-security.txt
- group: auth
  href: https://artifacts.apis.io/taraxe-com/well-known/taraxe-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taraxe-com-security.txt
- group: agent
  href: https://artifacts.apis.io/taraxe-com/well-known/taraxe-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taraxe-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/taraxe-com/hosts/taraxe-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taraxe-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/taraxe-com/vendors/taraxe-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taraxe-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.taraxe.com/mentions-legales/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.taraxe.com/confidentialite/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/taraxe
- group: docs
  title: ''
  type: Documentation
  url: https://www.taraxe.com/guides/
- group: auth
  href: https://artifacts.apis.io/taraxe-com/security/taraxe-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/taraxe-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/taraxe-com/security/taraxe-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taraxe-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.taraxe.com/
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host or documentation pages.
  evidence:
  - status: 0
    url: https://api.taraxe.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Taraxe is an AI assistant for entrepreneurs, integrating with existing AI tools like ChatGPT and Claude to automate tasks such as invoice reminders, contract signing, and postal services. It offers free development usage with paid options for sending letters, providing a bridge between AI agents and real-world actions in France.
image: https://www.taraxe.com/og.png
json_schemas:
- name: PostApiReveilV1WatchParcelRequest
  property_count: 1
  slug: taraxe-com-post-api-reveil-v1-watch-parcel-request
- name: PostHooksReveilRequest
  property_count: 1
  slug: taraxe-com-post-hooks-reveil-request
- name: PostPdfApiFusionnerRequest
  property_count: 1
  slug: taraxe-com-post-pdf-api-fusionner-request
- name: PostPdfApiFusionnerResponse
  property_count: 1
  slug: taraxe-com-post-pdf-api-fusionner-response
jsonld:
- class_count: 4
  name: Taraxe Com Context
  property_count: 4
  slug: taraxe-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.taraxe.com.
  name: Taraxe MCP Server
  slug: taraxe-com-mcp-yml
modified: '2026-11-26'
name: Taraxe
nav: Providers
network: true
overview: 'Taraxe is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Entrepreneurship, Automation, France, and Software-as-a-Service.


  The Taraxe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Taraxe''s developer surface includes documentation and 19 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Taraxe API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: taraxe-com-rules
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    base: 23.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.92
  coverage:
    artifact_dirs: 16
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 9.3
    discoverability: 76.7
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 25.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Taraxe Domain Security
  slug: taraxe-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Taraxe Vulnerability Disclosure
  slug: taraxe-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: taraxe-com
tags:
- Artificial Intelligence
- Entrepreneurship
- Automation
- France
- Software-as-a-Service
website: https://www.taraxe.com/
---
