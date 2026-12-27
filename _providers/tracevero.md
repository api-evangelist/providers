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
    mcp_registry_listing: listed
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: tracevero Agentic Access
  operation_count: 23
  slug: tracevero-agentic-access
  summary_line: 23 operations
api_count: 1
apis:
- baseURL: https://api.tracevero.com
  baseurl_source: declared
  description: The Abzug API from tracevero — 3 operation(s) for abzug.
  name: tracevero Abzug API
  slug: tracevero-abzug-api
- baseURL: https://api.tracevero.com
  baseurl_source: declared
  description: The Abzug.csv API from tracevero — 3 operation(s) for abzug.csv.
  name: tracevero Abzug.csv API
  slug: tracevero-abzug-csv-api
- baseURL: https://api.tracevero.com
  baseurl_source: declared
  description: The Aenderungen API from tracevero — 1 operation(s) for aenderungen.
  name: tracevero Aenderungen API
  slug: tracevero-aenderungen-api
- baseURL: https://api.tracevero.com
  baseurl_source: declared
  description: The Eintraege API from tracevero — 3 operation(s) for eintraege.
  name: tracevero Eintraege API
  slug: tracevero-eintraege-api
- baseURL: https://api.tracevero.com
  baseurl_source: declared
  description: The Eintraege.csv API from tracevero — 3 operation(s) for eintraege.csv.
  name: tracevero Eintraege.csv API
  slug: tracevero-eintraege-csv-api
- baseURL: https://api.tracevero.com
  baseurl_source: declared
  description: The Eintrag API from tracevero — 1 operation(s) for eintrag.
  name: tracevero Eintrag API
  slug: tracevero-eintrag-api
- baseURL: https://api.tracevero.com
  baseurl_source: declared
  description: The Kennzahlen API from tracevero — 1 operation(s) for kennzahlen.
  name: tracevero Kennzahlen API
  slug: tracevero-kennzahlen-api
- baseURL: https://api.tracevero.com
  baseurl_source: declared
  description: The Matrix API from tracevero — 1 operation(s) for matrix.
  name: tracevero Matrix API
  slug: tracevero-matrix-api
- baseURL: https://api.tracevero.com
  baseurl_source: declared
  description: The Namensraeume API from tracevero — 1 operation(s) for namensraeume.
  name: tracevero Namensraeume API
  slug: tracevero-namensraeume-api
- baseURL: https://api.tracevero.com
  baseurl_source: declared
  description: The Namensraum API from tracevero — 1 operation(s) for namensraum.
  name: tracevero Namensraum API
  slug: tracevero-namensraum-api
- baseURL: https://api.tracevero.com
  baseurl_source: declared
  description: The Openapi.json API from tracevero — 1 operation(s) for openapi.json.
  name: tracevero Openapi.json API
  slug: tracevero-openapi-json-api
- baseURL: https://api.tracevero.com
  baseurl_source: declared
  description: The Regeln API from tracevero — 1 operation(s) for regeln.
  name: tracevero Regeln API
  slug: tracevero-regeln-api
- baseURL: https://api.tracevero.com
  baseurl_source: declared
  description: The Suche API from tracevero — 1 operation(s) for suche.
  name: tracevero Suche API
  slug: tracevero-suche-api
- baseURL: https://api.tracevero.com
  baseurl_source: declared
  description: The Themen API from tracevero — 1 operation(s) for themen.
  name: tracevero Themen API
  slug: tracevero-themen-api
- baseURL: https://api.tracevero.com
  baseurl_source: declared
  description: The Tracevero API from tracevero — 1 operation(s) for tracevero.
  name: tracevero Tracevero API
  slug: tracevero-tracevero-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/tracevero/agentic-access/tracevero-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tracevero-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tracevero/rules/tracevero-rules.yml
  title: ''
  type: Spectral
  url: rules/tracevero-rules.yml
- group: auth
  href: https://artifacts.apis.io/tracevero/authentication/tracevero-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tracevero-authentication.yml
- group: design
  href: https://artifacts.apis.io/tracevero/errors/tracevero-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tracevero-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tracevero/conformance/tracevero-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tracevero-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tracevero/llms/tracevero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tracevero-llms.txt
- group: agent
  href: https://artifacts.apis.io/tracevero/mcp/tracevero-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tracevero-mcp.yml
- group: other
  href: https://artifacts.apis.io/tracevero/hosts/tracevero-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tracevero-hosts.yml
- group: build
  title: ''
  type: SDKs
  url: https://tracevero.com/automatisieren/sdk/tracevero.py
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tracevero.com/datenschutz
- group: start
  title: ''
  type: GettingStarted
  url: https://tracevero.com/werkzeuge/konfiguration
- group: auth
  href: https://artifacts.apis.io/tracevero/security/tracevero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tracevero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tracevero.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tracevero.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://api.tracevero.com/v2/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://tracevero.com/blog/
created: '2026-11-24'
description: tracevero provides a platform for app automation and a directory of MCP (Machine-Readable Catalog) servers. It enables users to discover, compare, and configure integrations between applications, offering tools to automate tasks such as saving Gmail attachments to Google Drive or syncing Outlook invoices to OneDrive. The service includes public test reports, evidence collections, and SDKs for various languages, facilitating streamlined workflow creation across cloud services.
image: https://tracevero.com/og.png
layout: provider
mcp_servers:
- description: ''
  name: tracevero MCP Server
  slug: tracevero-mcp-yml
modified: '2026-11-24'
name: tracevero
nav: Providers
network: true
overview: 'tracevero publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Abzug API, Abzug.csv API, Aenderungen API, and 12 more. Tagged areas include App Automation, MCP Server, Developer Tools, and API Registry.


  The tracevero catalog on APIs.io includes 1 Spectral governance ruleset.


  tracevero''s developer surface includes authentication, getting-started guide, documentation, API reference, engineering blog, and 11 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: tracevero API Rules
  rule_count: 35
  severity_counts:
    error: 28
    hint: 0
    info: 3
    warn: 4
  slug: tracevero-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 34.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.01
  coverage:
    artifact_dirs: 17
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 18.2
    contract_quality: 49.1
    developer_ergonomics: 48.8
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: tracevero Authentication
  slug: tracevero-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: tracevero Domain Security
  slug: tracevero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tracevero
tags:
- App Automation
- MCP Server
- Developer Tools
- API Registry
website: https://tracevero.com/
---
