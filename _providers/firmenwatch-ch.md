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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Firmenwatch Agentic Access
  operation_count: 16
  slug: firmenwatch-ch-agentic-access
  summary_line: 16 operations · 6 acting
api_count: 1
apis:
- description: REST API for Swiss company data, identity resolution and events.
  name: Firmenwatch API
  slug: firmenwatch-api
- baseURL: https://firmenwatch.ch/api/v1
  baseurl_source: declared
  description: 'Kuratiert erkannte Ereignisfolgen im eigenen Portfolio: priorisieren, amtlich belegen und mit Versionsschutz zurueckschreiben.'
  name: Firmenwatch Aktionen API
  slug: firmenwatch-ch-aktionen-api
- baseURL: https://firmenwatch.ch/api/v1
  baseurl_source: declared
  description: Verfuegbarkeit und Datenstand.
  name: Firmenwatch Betrieb API
  slug: firmenwatch-ch-betrieb-api
- baseURL: https://firmenwatch.ch/api/v1
  baseurl_source: declared
  description: Der chronologische Strom der Handelsregister- und Konkurspublikationen.
  name: Firmenwatch Ereignisse API
  slug: firmenwatch-ch-ereignisse-api
- baseURL: https://firmenwatch.ch/api/v1
  baseurl_source: declared
  description: Suche und Einzelabfrage von Rechtseinheiten.
  name: Firmenwatch Firmen API
  slug: firmenwatch-ch-firmen-api
- baseURL: https://firmenwatch.ch/api/v1
  baseurl_source: declared
  description: Schluesselfreie, dauerhaft per UID adressierbare Identitaetskerne.
  name: Firmenwatch Identitaet API
  slug: firmenwatch-ch-identitaet-api
- baseURL: https://firmenwatch.ch/api/v1
  baseurl_source: declared
  description: Grosse ERP- und CRM-Bestaende resumierbar bereitstellen und erst beim Commit atomar als ueberwachtes Portfolio veroeffentlichen.
  name: Firmenwatch Portfolios API
  slug: firmenwatch-ch-portfolios-api
- baseURL: https://firmenwatch.ch/api/v1
  baseurl_source: declared
  description: Pruefung und Normalisierung von Unternehmens-Identifikationsnummern.
  name: Firmenwatch UID API
  slug: firmenwatch-ch-uid-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/firmenwatch-ch/capabilities/firmenwatch-ch-capability-edges.yml
  title: Firmenwatch Business Capability Map
  type: CapabilityMap
  url: capabilities/firmenwatch-ch-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/firmenwatch-ch/agentic-access/firmenwatch-ch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/firmenwatch-ch-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/firmenwatch-ch/rules/firmenwatch-ch-rules.yml
  title: ''
  type: Spectral
  url: rules/firmenwatch-ch-rules.yml
- group: design
  href: https://artifacts.apis.io/firmenwatch-ch/json-ld/firmenwatch-ch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/firmenwatch-ch-context.jsonld
- group: design
  href: https://artifacts.apis.io/firmenwatch-ch/vocabulary/firmenwatch-ch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/firmenwatch-ch-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/firmenwatch-ch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/firmenwatch-ch/data-model/firmenwatch-ch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/firmenwatch-ch-data-model.yml
- group: design
  href: https://artifacts.apis.io/firmenwatch-ch/errors/firmenwatch-ch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/firmenwatch-ch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/firmenwatch-ch/conformance/firmenwatch-ch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/firmenwatch-ch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/firmenwatch-ch/llms/firmenwatch-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/firmenwatch-ch-llms.txt
- group: build
  href: https://artifacts.apis.io/firmenwatch-ch/mcp/firmenwatch-ch-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/firmenwatch-ch-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/firmenwatch-ch/mcp/firmenwatch-ch-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/firmenwatch-ch-mcp.yml
- group: other
  href: https://artifacts.apis.io/firmenwatch-ch/hosts/firmenwatch-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firmenwatch-ch-hosts.yml
- group: other
  href: https://artifacts.apis.io/firmenwatch-ch/vendors/firmenwatch-ch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/firmenwatch-ch-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://firmenwatch.ch/en/support
- group: auth
  href: https://artifacts.apis.io/firmenwatch-ch/authentication/firmenwatch-ch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/firmenwatch-ch-authentication.yml
- group: auth
  href: https://artifacts.apis.io/firmenwatch-ch/security/firmenwatch-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firmenwatch-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firmenwatch.ch/
created: '2026-11-08'
description: Firmenwatch provides automated monitoring of Swiss companies by tracking changes in the commercial register. Users can watch customers and suppliers, receive alerts on updates, and keep up to 25 companies free of charge. The service helps businesses stay compliant and informed about their partners in Switzerland.
image: https://firmenwatch.ch/opengraph-image
jsonld:
- class_count: 50
  name: Firmenwatch Ch Context
  property_count: 219
  slug: firmenwatch-ch-context
layout: provider
mcp_servers:
- description: Remote MCP server at firmenwatch.ch.
  name: Firmenwatch MCP Server
  slug: firmenwatch-ch-mcp-yml
modified: '2026-11-08'
name: Firmenwatch
nav: Providers
network: true
overview: 'Firmenwatch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Aktionen API, Betrieb API, Ereignisse API, and 5 more. Tagged areas include Swiss, Monitoring, Commercial-Register, Alerts, and Business Intelligence.


  The Firmenwatch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Firmenwatch''s developer surface includes support, authentication, and 16 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Firmenwatch API Rules
  rule_count: 75
  severity_counts:
    error: 62
    hint: 0
    info: 4
    warn: 9
  slug: firmenwatch-ch-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 30.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.06
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 69.2
    developer_ergonomics: 13.4
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 33.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Firmenwatch Authentication
  slug: firmenwatch-ch-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Firmenwatch Domain Security
  slug: firmenwatch-ch-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: search-company
  slug: firmenwatch-ch-search-company
  url: https://artifacts.apis.io/firmenwatch-ch/skills/firmenwatch-ch-search-company.md
slug: firmenwatch-ch
tags:
- Swiss
- Monitoring
- Commercial-Register
- Alerts
- Business Intelligence
website: https://firmenwatch.ch/
---
