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
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: phishunt Agentic Access
  operation_count: 15
  slug: phishunt-io-agentic-access
  summary_line: 15 operations
api_count: 1
apis:
- baseURL: https://phishunt.io
  baseurl_source: declared
  description: The Analyze API from phishunt — 2 operation(s) for analyze.
  name: phishunt Analyze API
  slug: phishunt-io-analyze-api
- baseURL: https://phishunt.io
  baseurl_source: declared
  description: The Brands API from phishunt — 1 operation(s) for brands.
  name: phishunt Brands API
  slug: phishunt-io-brands-api
- baseURL: https://phishunt.io
  baseurl_source: declared
  description: The Campaigns API from phishunt — 3 operation(s) for campaigns.
  name: phishunt Campaigns API
  slug: phishunt-io-campaigns-api
- baseURL: https://phishunt.io
  baseurl_source: declared
  description: The Certs API from phishunt — 1 operation(s) for certs.
  name: phishunt Certs API
  slug: phishunt-io-certs-api
- baseURL: https://phishunt.io
  baseurl_source: declared
  description: The Domains API from phishunt — 2 operation(s) for domains.
  name: phishunt Domains API
  slug: phishunt-io-domains-api
- baseURL: https://phishunt.io
  baseurl_source: declared
  description: The Enrich API from phishunt — 1 operation(s) for enrich.
  name: phishunt Enrich API
  slug: phishunt-io-enrich-api
- baseURL: https://phishunt.io
  baseurl_source: declared
  description: The Feed.csv API from phishunt — 1 operation(s) for feed.csv.
  name: phishunt Feed.csv API
  slug: phishunt-io-feed-csv-api
- baseURL: https://phishunt.io
  baseurl_source: declared
  description: The Feed.json API from phishunt — 1 operation(s) for feed.json.
  name: phishunt Feed.json API
  slug: phishunt-io-feed-json-api
- baseURL: https://phishunt.io
  baseurl_source: declared
  description: The Feed.txt API from phishunt — 1 operation(s) for feed.txt.
  name: phishunt Feed.txt API
  slug: phishunt-io-feed-txt-api
- baseURL: https://phishunt.io
  baseurl_source: declared
  description: The Search.json API from phishunt — 1 operation(s) for search.json.
  name: phishunt Search.json API
  slug: phishunt-io-search-json-api
- baseURL: https://phishunt.io
  baseurl_source: declared
  description: The Stix API from phishunt — 1 operation(s) for stix.
  name: phishunt Stix API
  slug: phishunt-io-stix-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/phishunt-io/capabilities/phishunt-io-capability-edges.yml
  title: phishunt Business Capability Map
  type: CapabilityMap
  url: capabilities/phishunt-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/phishunt-io/agentic-access/phishunt-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/phishunt-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/phishunt-io/rules/phishunt-io-rules.yml
  title: ''
  type: Spectral
  url: rules/phishunt-io-rules.yml
- group: design
  href: https://artifacts.apis.io/phishunt-io/json-ld/phishunt-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/phishunt-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/phishunt-io/vocabulary/phishunt-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/phishunt-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/phishunt-io/data-model/phishunt-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/phishunt-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/phishunt-io/security/phishunt-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/phishunt-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/phishunt-io/errors/phishunt-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/phishunt-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/phishunt-io/conformance/phishunt-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/phishunt-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/phishunt-io/llms/phishunt-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phishunt-io-llms.txt
- group: build
  href: https://artifacts.apis.io/phishunt-io/mcp/phishunt-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/phishunt-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/phishunt-io/mcp/phishunt-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/phishunt-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/phishunt-io/well-known/phishunt-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/phishunt-io-security.txt
- group: agent
  href: https://artifacts.apis.io/phishunt-io/well-known/phishunt-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phishunt-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/phishunt-io/hosts/phishunt-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/phishunt-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/phishunt-io/vendors/phishunt-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/phishunt-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://phishunt.io/tos/
- group: start
  title: ''
  type: Login
  url: https://phishunt.io/api/v1/analyze?url=https://amazon-secure-login.example.com/signin
- group: docs
  title: ''
  type: Documentation
  url: https://phishunt.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://phishunt.io/api/
- group: auth
  href: https://artifacts.apis.io/phishunt-io/authentication/phishunt-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/phishunt-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/phishunt-io/security/phishunt-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/phishunt-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/phishunt-io/security/phishunt-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phishunt-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phishunt.io/
created: '2026-11-20'
description: Phishunt is a free, open‑source project that provides real‑time feeds of suspicious phishing websites and domains. It aggregates data from multiple threat‑intelligence sources, enriches each entry with contextual details, and offers downloadable feeds in TXT, JSON, and CSV formats. The service also includes an API for programmatic access, documentation for integration, and a community‑driven approach to help security teams detect and block phishing attacks quickly.
image: https://phishunt.io/static/img/og-card.png
json_schemas:
- name: AnalyzeDeepResponse
  property_count: 15
  slug: phishunt-io-analyze-deep-response
- name: AnalyzeResponse
  property_count: 11
  slug: phishunt-io-analyze-response
- name: ArchivedCampaign
  property_count: 14
  slug: phishunt-io-archived-campaign
- name: Campaign
  property_count: 24
  slug: phishunt-io-campaign
- name: RelatedResponse
  property_count: 8
  slug: phishunt-io-related-response
- name: Site
  property_count: 22
  slug: phishunt-io-site
jsonld:
- class_count: 25
  name: Phishunt Io Context
  property_count: 140
  slug: phishunt-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.phishunt.io.
  name: phishunt MCP Server
  slug: phishunt-io-mcp-yml
modified: '2026-11-20'
name: phishunt
nav: Providers
network: true
overview: 'phishunt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Analyze API, Brands API, Campaigns API, and 8 more. Tagged areas include Security, Threat Intelligence, Phishing, Open Source, and Real-Time.


  The phishunt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  phishunt''s developer surface includes documentation, API reference, authentication, and 21 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: phishunt API Rules
  rule_count: 60
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 7
  slug: phishunt-io-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    base: 39.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.23
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: phishunt Authentication
  slug: phishunt-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: phishunt Domain Security
  slug: phishunt-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: phishunt Vulnerability Disclosure
  slug: phishunt-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: phishunt-io
tags:
- Security
- Threat Intelligence
- Phishing
- Open Source
- Real-Time
- Community
website: https://phishunt.io/
---
