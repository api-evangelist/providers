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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Erechio Agentic Access
  operation_count: 2
  slug: erechio-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api.erechio.de
  baseurl_source: declared
  description: E-Rechnung prüfen
  name: Erechio Prüfen API
  slug: erechio-pr-fen-api
- baseURL: https://api.erechio.de
  baseurl_source: declared
  conformant_ops: 1
  description: Zustand des Dienstes
  name: Erechio Status API
  slug: erechio-status-api
- baseURL: https://api.erechio.de
  baseurl_source: declared
  description: E-Rechnung prüfen
  name: Erechio Prüfen API
  slug: erechio-pr-fen-api
- baseURL: https://api.erechio.de
  baseurl_source: declared
  conformant_ops: 1
  description: Zustand des Dienstes
  name: Erechio Status API
  slug: erechio-status-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/erechio/mcp/erechio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/erechio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/erechio/well-known/erechio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/erechio-well-known.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://erechio.de/en/api.html
- group: agent
  href: https://artifacts.apis.io/erechio/agentic-access/erechio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/erechio-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/erechio/rules/erechio-rules.yml
  title: ''
  type: Spectral
  url: rules/erechio-rules.yml
- group: design
  href: https://artifacts.apis.io/erechio/json-ld/erechio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/erechio-context.jsonld
- group: design
  href: https://artifacts.apis.io/erechio/vocabulary/erechio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/erechio-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/erechio/data-model/erechio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/erechio-data-model.yml
- group: design
  href: https://artifacts.apis.io/erechio/errors/erechio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/erechio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/erechio/conformance/erechio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/erechio-conformance.yml
- group: other
  href: https://artifacts.apis.io/erechio/hosts/erechio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/erechio-hosts.yml
- group: auth
  href: https://artifacts.apis.io/erechio/authentication/erechio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/erechio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/erechio/security/erechio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/erechio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://erechio.de
- group: docs
  title: ''
  type: Documentation
  url: https://erechio.de/api/openapi.json
- group: docs
  title: ''
  type: Documentation
  url: https://erechio.de/api/einstieg.html
- group: start
  title: ''
  type: GettingStarted
  url: https://erechio.de/api/einstieg.html
- group: commercial
  title: ''
  type: Pricing
  url: https://erechio.de/api/
- group: operate
  title: ''
  type: StatusPage
  url: https://erechio.de/status.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://erechio.de/agb.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://erechio.de/datenschutz.html
- group: other
  title: ''
  type: Imprint
  url: https://erechio.de/impressum.html
created: '2026-11-10'
description: Erechio provides a free REST API for validating German e‑invoices according to XRechnung and ZUGFeRD standards, using the official KoSIT rules. Users can upload invoices via the browser or API, receive detailed error explanations in German, and test up to 50 documents per month without payment. The service is hosted in Nürnberg, Germany, and offers a public endpoint at https://api.erechio.de. An English quickstart is at https://erechio.de/en/api.html; the German docs are the full reference. The free test key (50 documents per month) is open to everyone; paid plans are for businesses based in Germany.
image: https://erechio.de/assets/og/start.png
json_schemas:
- name: Ergebnis
  property_count: 18
  slug: erechio-ergebnis
- name: Status
  property_count: 6
  slug: erechio-status
jsonld:
- class_count: 7
  name: Erechio Context
  property_count: 38
  slug: erechio-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.erechio.de.
  name: Erechio MCP Server
  slug: erechio-mcp-yml
modified: '2026-11-11'
name: Erechio
nav: Providers
network: true
overview: 'Erechio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Prüfen API, Status API, and 2 more. Tagged areas include German, E-invoice, Validation, XRechnung, and ZUGFeRD.


  The Erechio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Erechio''s developer surface includes getting-started guide, authentication, documentation, pricing, and 18 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Erechio API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: erechio-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 41.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.31
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 33.3
    discoverability: 78.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Erechio Authentication
  slug: erechio-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Erechio Domain Security
  slug: erechio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: erechio
tags:
- German
- E-invoice
- Validation
- XRechnung
- ZUGFeRD
- KoSIT
website: https://erechio.de
---
