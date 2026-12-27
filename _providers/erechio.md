---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: eRechio Agentic Access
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
- description: Remote Model Context Protocol server (Streamable HTTP) exposing invoice validation, rule explanation and status tools to AI agents.
  name: eRechio MCP Server
  slug: erechio-mcp
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/erechio/rate-limits/erechio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/erechio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/erechio/plans/erechio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/erechio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/erechio/changelog/erechio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/erechio-changelog.yml
- group: design
  href: https://artifacts.apis.io/erechio/conventions/erechio-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/erechio-conventions.yml
- group: design
  href: https://artifacts.apis.io/erechio/conventions/erechio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/erechio-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://erechio.de/api/aenderungen.html
- group: design
  href: https://artifacts.apis.io/erechio/lifecycle/erechio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/erechio-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/erechio/mcp/erechio-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/erechio-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/erechio/integrations/erechio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/erechio-integration-edges.yml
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
- group: start
  title: ''
  type: DeveloperPortal
  url: https://erechio.de/api/
- group: operate
  title: ''
  type: ChangeLog
  url: https://erechio.de/api/aenderungen.html
- group: docs
  title: ''
  type: Documentation
  url: https://erechio.de/en/guides/
- group: operate
  title: ''
  type: Support
  url: mailto:info@erechio.de
- group: other
  title: ''
  type: APICatalog
  url: https://erechio.de/.well-known/api-catalog
- group: other
  title: ''
  type: APICatalog
  url: https://api.erechio.de/.well-known/api-catalog
created: '2026-11-10'
description: eRechio is a German service for validating e-invoices (XRechnung UBL/CII and the XML of ZUGFeRD / Factur-X invoices) against the XML schema and the official KoSIT Schematron rules, with every finding explained in German. It offers a REST API at https://api.erechio.de (POST /v1/validate with an optional Idempotency-Key header, GET /v1/status), a remote MCP server at https://api.erechio.de/mcp for AI agents (registry name de.erechio/erechio), an RFC 9727 api-catalog on both hosts, a published versioning and deprecation policy, and a status page. A free test key covers 50 documents per month; paid plans are for businesses based in Germany. Hosted in Nürnberg.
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
- description: Remote MCP server at api.erechio.de requiring an API key; 3 tools listed.
  name: eRechio MCP server
  slug: erechio-mcp-server
modified: '2026-12-03'
name: eRechio
nav: Providers
network: true
overview: 'eRechio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Prüfen API, Status API, and 1 more. Tagged areas include German, E-invoice, Validation, XRechnung, and ZUGFeRD.


  The eRechio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  eRechio''s developer surface includes changelog, getting-started guide, authentication, documentation, pricing, support, and 31 more developer resources.'
plans:
- name: eRechio Plans Pricing
  plan_count: 3
  slug: erechio-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: eRechio Rate Limits
  slug: erechio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: eRechio API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: erechio-rules
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 57.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.87
  coverage:
    artifact_dirs: 25
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 80.7
    developer_ergonomics: 46.5
    discoverability: 78.3
    operational_transparency: 54.8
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
  previous_composite: 57.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: eRechio Authentication
  slug: erechio-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: eRechio Domain Security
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
