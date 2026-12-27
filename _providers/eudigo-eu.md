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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Eudigo Agentic Access
  operation_count: 13
  slug: eudigo-eu-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- baseURL: https://api.eudigo.eu
  baseurl_source: declared
  description: Key dates of the EUDI Wallet rollout
  name: Eudigo Deadlines API
  slug: eudigo-eu-deadlines-api
- baseURL: https://api.eudigo.eu
  baseurl_source: declared
  description: Standards, versions, reference implementation
  name: Eudigo Developers API
  slug: eudigo-eu-developers-api
- baseURL: https://api.eudigo.eu
  baseurl_source: declared
  description: EUDI Wallet status per member state
  name: Eudigo Index API
  slug: eudigo-eu-index-api
- baseURL: https://api.eudigo.eu
  baseurl_source: declared
  description: Glossary, articles and weekly news
  name: Eudigo Knowledge API
  slug: eudigo-eu-knowledge-api
- baseURL: https://api.eudigo.eu
  baseurl_source: declared
  description: National relying party registers (from 24 Dec 2026)
  name: Eudigo Registers API
  slug: eudigo-eu-registers-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/eudigo-eu/capabilities/eudigo-eu-capability-edges.yml
  title: Eudigo Business Capability Map
  type: CapabilityMap
  url: capabilities/eudigo-eu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eudigo-eu/agentic-access/eudigo-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eudigo-eu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/eudigo-eu/rules/eudigo-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/eudigo-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/eudigo-eu/json-ld/eudigo-eu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eudigo-eu-context.jsonld
- group: design
  href: https://artifacts.apis.io/eudigo-eu/vocabulary/eudigo-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eudigo-eu-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eudigo-eu/data-model/eudigo-eu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eudigo-eu-data-model.yml
- group: auth
  href: https://artifacts.apis.io/eudigo-eu/security/eudigo-eu-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/eudigo-eu-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/eudigo-eu/errors/eudigo-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eudigo-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eudigo-eu/conformance/eudigo-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eudigo-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eudigo-eu/llms/eudigo-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eudigo-eu-llms.txt
- group: agent
  href: https://artifacts.apis.io/eudigo-eu/mcp/eudigo-eu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eudigo-eu-mcp.yml
- group: auth
  href: https://artifacts.apis.io/eudigo-eu/well-known/eudigo-eu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eudigo-eu-security.txt
- group: agent
  href: https://artifacts.apis.io/eudigo-eu/well-known/eudigo-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eudigo-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/eudigo-eu/hosts/eudigo-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eudigo-eu-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eu-digital-identity-wallet
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework/releases/tag/v3.0.0
- group: auth
  href: https://artifacts.apis.io/eudigo-eu/security/eudigo-eu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eudigo-eu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eudigo-eu/security/eudigo-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eudigo-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eudigo.eu/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://eudigo.eu/en/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://eudigo.eu/en/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://eudigo.eu/en/developers/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://eudigo.eu/en/developers/api/
- group: operate
  title: ''
  type: Support
  url: https://eudigo.eu/en/about/
- group: company
  title: ''
  type: Blog
  url: https://eudigo.eu/en/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eudigo.eu/en/developers/api/#terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eudigo.eu/en/privacy/
- group: commercial
  href: https://artifacts.apis.io/eudigo-eu/terms/eudigo-eu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eudigo-eu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eudigo-eu/privacy/eudigo-eu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eudigo-eu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eudigo-eu/eligibility/eudigo-eu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eudigo-eu-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eudigo-eu/ai-preferences/eudigo-eu-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eudigo-eu-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eudigo-eu/data-license/eudigo-eu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eudigo-eu-data-license.yml
created: '2026-11-07'
description: Eudigo provides an independent guide and EU-wide index for the European Digital Identity Wallet, offering deadlines, mandatory acceptance information, relying party registration details, and data from all 27 member states, all under CC BY 4.0. The platform aggregates official sources, presents them with dates, and supplies a free public API and MCP server for developers.
image: https://eudigo.eu/og/default.png
jsonld:
- class_count: 2
  name: Eudigo Eu Context
  property_count: 6
  slug: eudigo-eu-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.eudigo.eu.
  name: Eudigo MCP Server
  slug: eudigo-eu-mcp-yml
modified: '2026-11-07'
name: Eudigo
nav: Providers
network: true
overview: 'Eudigo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Deadlines API, Developers API, Index API, and 2 more. Tagged areas include Digital Identity, EUDI Wallet, EU, Open Data, and Guides.


  The Eudigo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Eudigo''s developer surface includes changelog, documentation, API reference, getting-started guide, support, engineering blog, and 26 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Eudigo API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: eudigo-eu-rules
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 13.3
      score: 24.3
      weight: 0.15
    base: 48.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.91
  coverage:
    artifact_dirs: 26
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 65.2
    contract_governance: 22.0
    contract_quality: 46.1
    developer_ergonomics: 44.2
    discoverability: 85.0
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Eudigo Domain Security
  slug: eudigo-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Eudigo Vulnerability Disclosure
  slug: eudigo-eu-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: eudigo-eu
tags:
- Digital Identity
- EUDI Wallet
- EU
- Open Data
- Guides
website: https://eudigo.eu/
---
