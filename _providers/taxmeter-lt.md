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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 1
  name: Taxmeter Agentic Access
  operation_count: 34
  slug: taxmeter-lt-agentic-access
  summary_line: 34 operations · 30 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.taxmeter.lt
  baseurl_source: declared
  description: The Agent API from Taxmeter — 33 operation(s) for agent.
  name: Taxmeter Agent API
  slug: taxmeter-lt-agent-api
- baseURL: https://app.taxmeter.lt
  baseurl_source: declared
  description: The Upload API from Taxmeter — 1 operation(s) for upload.
  name: Taxmeter Upload API
  slug: taxmeter-lt-upload-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/taxmeter-lt/capabilities/taxmeter-lt-capability-edges.yml
  title: Taxmeter Business Capability Map
  type: CapabilityMap
  url: capabilities/taxmeter-lt-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/taxmeter-lt/agentic-access/taxmeter-lt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taxmeter-lt-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/taxmeter-lt/rules/taxmeter-lt-rules.yml
  title: ''
  type: Spectral
  url: rules/taxmeter-lt-rules.yml
- group: design
  href: https://artifacts.apis.io/taxmeter-lt/json-ld/taxmeter-lt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/taxmeter-lt-context.jsonld
- group: design
  href: https://artifacts.apis.io/taxmeter-lt/vocabulary/taxmeter-lt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taxmeter-lt-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/taxmeter-lt/data-model/taxmeter-lt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/taxmeter-lt-data-model.yml
- group: design
  href: https://artifacts.apis.io/taxmeter-lt/errors/taxmeter-lt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taxmeter-lt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taxmeter-lt/conformance/taxmeter-lt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taxmeter-lt-conformance.yml
- group: agent
  href: https://artifacts.apis.io/taxmeter-lt/llms/taxmeter-lt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taxmeter-lt-llms.txt
- group: other
  href: https://artifacts.apis.io/taxmeter-lt/hosts/taxmeter-lt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taxmeter-lt-hosts.yml
- group: other
  href: https://artifacts.apis.io/taxmeter-lt/vendors/taxmeter-lt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taxmeter-lt-vendors.yml
- group: auth
  href: https://artifacts.apis.io/taxmeter-lt/scopes/taxmeter-lt-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/taxmeter-lt-scopes.yml
- group: auth
  href: https://artifacts.apis.io/taxmeter-lt/authentication/taxmeter-lt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taxmeter-lt-authentication.yml
- group: auth
  href: https://artifacts.apis.io/taxmeter-lt/security/taxmeter-lt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taxmeter-lt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taxmeter.lt/
- group: docs
  title: ''
  type: Documentation
  url: https://taxmeter.lt/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://taxmeter.lt/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taxmeter.lt/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taxmeter.lt/legal/privacy
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://taxmeter.lt/legal/dpa
- group: other
  title: ''
  type: RetentionPolicy
  url: https://taxmeter.lt/legal/retention
created: '2026-11-25'
description: Taxmeter provides AI‑assisted bookkeeping for Lithuanian small businesses, automatically extracting invoice data, generating i.SAF registers and FR0600 work sheets. The platform lets agents like ChatGPT, Claude, Grok or Codex work through a MCP or HTTP API to prepare monthly VAT filings, while offering a web UI for document upload and review. It targets VAT‑registered companies, offering a free starter tier and paid plans for ongoing compliance.
image: https://taxmeter.lt/media/poster.jpg
json_schemas:
- name: SourcePage
  property_count: 5
  slug: taxmeter-lt-source-page
jsonld:
- class_count: 3
  name: Taxmeter Lt Context
  property_count: 7
  slug: taxmeter-lt-context
layout: provider
modified: '2026-11-25'
name: Taxmeter
nav: Providers
network: true
overview: 'Taxmeter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Agent API and Upload API. Tagged areas include Accounting, Artificial Intelligence, Bookkeeping, VAT, and Lithuania.


  The Taxmeter catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Taxmeter''s developer surface includes authentication, documentation, API reference, and 18 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Taxmeter API Rules
  rule_count: 61
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 7
  slug: taxmeter-lt-rules
scopes:
- name: Taxmeter Scopes
  scope_count: 7
  slug: taxmeter-lt-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.82
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 60.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - lithuania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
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
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Taxmeter Authentication
  slug: taxmeter-lt-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Taxmeter Domain Security
  slug: taxmeter-lt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: taxmeter-lt
tags:
- Accounting
- Artificial Intelligence
- Bookkeeping
- VAT
- Lithuania
website: https://taxmeter.lt/
---
