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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 87
  human_in_the_loop: 1
  name: Jahresabschluss.io Agentic Access
  operation_count: 173
  slug: jahresabschluss-io-agentic-access
  summary_line: 173 operations · 87 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Hosted Model Context Protocol server (Streamable HTTP) that acts as a thin adapter over the Bookkeeping API with the same rights. Consumer AI apps (claude.ai, ChatGPT) connect at https://jahresabschlu
  name: Jahresabschluss.io Bookkeeping MCP Server
  slug: bookkeeping-mcp
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Accruals API from Jahresabschluss.io, for accruals.
  name: Jahresabschluss.io Accruals API
  slug: jahresabschluss-io-accruals-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Afa Runs API from Jahresabschluss.io, for afa runs.
  name: Jahresabschluss.io Afa Runs API
  slug: jahresabschluss-io-afa-runs-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Annual Reports API from Jahresabschluss.io, for annual reports.
  name: Jahresabschluss.io Annual Reports API
  slug: jahresabschluss-io-annual-reports-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: Saldenliste und offene Posten.
  name: Jahresabschluss.io Auswertungen API
  slug: jahresabschluss-io-auswertungen-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Bank Accounts API from Jahresabschluss.io, for bank accounts.
  name: Jahresabschluss.io Bank Accounts API
  slug: jahresabschluss-io-bank-accounts-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: Kontoumsätze.
  name: Jahresabschluss.io Bank API
  slug: jahresabschluss-io-bank-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Bank Statements API from Jahresabschluss.io, for bank statements.
  name: Jahresabschluss.io Bank Statements API
  slug: jahresabschluss-io-bank-statements-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Bank Transactions API from Jahresabschluss.io, for bank transactions.
  name: Jahresabschluss.io Bank Transactions API
  slug: jahresabschluss-io-bank-transactions-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: Ausgangs- und Eingangsrechnungen, Belegeingang (PDF, Bild, XRechnung).
  name: Jahresabschluss.io Belege API
  slug: jahresabschluss-io-belege-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: Journal lesen, buchen, stornieren.
  name: Jahresabschluss.io Buchungen API
  slug: jahresabschluss-io-buchungen-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Cash Book API from Jahresabschluss.io, for cash book.
  name: Jahresabschluss.io Cash Book API
  slug: jahresabschluss-io-cash-book-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Disclosure Files API from Jahresabschluss.io, for disclosure files.
  name: Jahresabschluss.io Disclosure Files API
  slug: jahresabschluss-io-disclosure-files-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: 'Einnahmen-Überschuss-Rechnung (§ 4 Abs. 3 EStG): Anlagenverzeichnis, Anlage EÜR, Zahlungen zu Rechnungen.'
  name: Jahresabschluss.io EÜR API
  slug: jahresabschluss-io-eur-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Export API from Jahresabschluss.io, for export.
  name: Jahresabschluss.io Export API
  slug: jahresabschluss-io-export-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Fixed Assets API from Jahresabschluss.io, for fixed assets.
  name: Jahresabschluss.io Fixed Assets API
  slug: jahresabschluss-io-fixed-assets-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Gesellschaft API from Jahresabschluss.io, for gesellschaft.
  name: Jahresabschluss.io Gesellschaft API
  slug: jahresabschluss-io-gesellschaft-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Korrekturen API from Jahresabschluss.io, for korrekturen.
  name: Jahresabschluss.io Korrekturen API
  slug: jahresabschluss-io-korrekturen-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Lager API from Jahresabschluss.io, for lager.
  name: Jahresabschluss.io Lager API
  slug: jahresabschluss-io-lager-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: Stapelimport und Datei-Export für ERP-Anbindungen.
  name: Jahresabschluss.io Massendaten API
  slug: jahresabschluss-io-massendaten-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Mehrbuchführung API from Jahresabschluss.io, for mehrbuchführung.
  name: Jahresabschluss.io Mehrbuchführung API
  slug: jahresabschluss-io-mehrbuchfuhrung-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Periods API from Jahresabschluss.io, for periods.
  name: Jahresabschluss.io Periods API
  slug: jahresabschluss-io-periods-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Provisions API from Jahresabschluss.io, for provisions.
  name: Jahresabschluss.io Provisions API
  slug: jahresabschluss-io-provisions-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Rechnungen API from Jahresabschluss.io, for rechnungen.
  name: Jahresabschluss.io Rechnungen API
  slug: jahresabschluss-io-rechnungen-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Saldenliste API from Jahresabschluss.io, for saldenliste.
  name: Jahresabschluss.io Saldenliste API
  slug: jahresabschluss-io-saldenliste-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: Gesellschaft, Geschäftsjahre, Kontenrahmen.
  name: Jahresabschluss.io Stammdaten API
  slug: jahresabschluss-io-stammdaten-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Steuern API from Jahresabschluss.io, for steuern.
  name: Jahresabschluss.io Steuern API
  slug: jahresabschluss-io-steuern-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Tax API from Jahresabschluss.io, for tax.
  name: Jahresabschluss.io Tax API
  slug: jahresabschluss-io-tax-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Team API from Jahresabschluss.io, for team.
  name: Jahresabschluss.io Team API
  slug: jahresabschluss-io-team-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: The Vat Returns API from Jahresabschluss.io, for vat returns.
  name: Jahresabschluss.io Vat Returns API
  slug: jahresabschluss-io-vat-returns-api
- baseURL: https://kfcwjqgdotlksjmdfxjd.supabase.co/functions/v1/bookkeeping-api/v1
  baseurl_source: declared
  description: Signierte Ereignis-Zustellung an eigene Systeme.
  name: Jahresabschluss.io Webhooks API
  slug: jahresabschluss-io-webhooks-api
artifact_total: 50
common:
- group: agent
  href: https://artifacts.apis.io/jahresabschluss-io/agentic-access/jahresabschluss-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jahresabschluss-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/jahresabschluss-io/rate-limits/jahresabschluss-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jahresabschluss-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jahresabschluss-io/plans/jahresabschluss-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jahresabschluss-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jahresabschluss-io/rules/jahresabschluss-io-rules.yml
  title: ''
  type: Spectral
  url: rules/jahresabschluss-io-rules.yml
- group: design
  href: https://artifacts.apis.io/jahresabschluss-io/json-ld/jahresabschluss-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jahresabschluss-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/jahresabschluss-io/vocabulary/jahresabschluss-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jahresabschluss-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jahresabschluss-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jahresabschluss-io/data-model/jahresabschluss-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jahresabschluss-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/jahresabschluss-io/changelog/jahresabschluss-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jahresabschluss-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/jahresabschluss-io/conventions/jahresabschluss-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/jahresabschluss-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/jahresabschluss-io/conventions/jahresabschluss-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jahresabschluss-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/jahresabschluss-io/sandbox/jahresabschluss-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/jahresabschluss-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/jahresabschluss-io/scopes/jahresabschluss-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/jahresabschluss-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/jahresabschluss-io/lifecycle/jahresabschluss-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jahresabschluss-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jahresabschluss-io/errors/jahresabschluss-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jahresabschluss-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jahresabschluss-io/conformance/jahresabschluss-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jahresabschluss-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/jahresabschluss-io/overlays/jahresabschluss-io-bookkeeping-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/jahresabschluss-io-bookkeeping-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/jahresabschluss-io/llms/jahresabschluss-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jahresabschluss-io-llms.txt
- group: build
  href: https://artifacts.apis.io/jahresabschluss-io/mcp/jahresabschluss-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/jahresabschluss-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/jahresabschluss-io/mcp/jahresabschluss-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jahresabschluss-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/jahresabschluss-io/well-known/jahresabschluss-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jahresabschluss-io-security.txt
- group: agent
  href: https://artifacts.apis.io/jahresabschluss-io/well-known/jahresabschluss-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jahresabschluss-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/jahresabschluss-io/hosts/jahresabschluss-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jahresabschluss-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/jahresabschluss-io/integrations/jahresabschluss-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/jahresabschluss-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/jahresabschluss-io/vendors/jahresabschluss-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/jahresabschluss-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/jahresabschluss-io/packages/jahresabschluss-io-packages.yml
  title: ''
  type: SDKs
  url: packages/jahresabschluss-io-packages.yml
- group: build
  href: https://artifacts.apis.io/jahresabschluss-io/packages/jahresabschluss-io-packages.yml
  title: ''
  type: Packages
  url: packages/jahresabschluss-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/jahresabschluss-io/authentication/jahresabschluss-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jahresabschluss-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jahresabschluss-io/security/jahresabschluss-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jahresabschluss-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jahresabschluss-io/security/jahresabschluss-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jahresabschluss-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jahresabschluss.io/
- group: docs
  title: ''
  type: Documentation
  url: https://jahresabschluss.io/buchhaltung-api
- group: commercial
  title: ''
  type: Pricing
  url: https://jahresabschluss.io/preise
- group: start
  title: ''
  type: SignUp
  url: https://jahresabschluss.io/register
- group: start
  title: ''
  type: Login
  url: https://jahresabschluss.io/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jahresabschluss.io/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jahresabschluss.io/agb
- group: operate
  title: ''
  type: ChangeLog
  url: https://jahresabschluss.io/aenderungen
- group: auth
  title: ''
  type: Security
  url: https://jahresabschluss.io/security
- group: operate
  title: ''
  type: Support
  url: https://jahresabschluss.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://jahresabschluss.io/datenschutz
- group: other
  title: ''
  type: DataResidency
  url: https://jahresabschluss.io/security
created: '2026-12-25'
description: 'Jahresabschluss.io is German accounting and tax software operated by MLR Ventures GmbH (Münster) for corporations, partnerships, sole traders and freelancers: AI-assisted double-entry bookkeeping (SKR03/SKR04) and cash-basis EÜR, VAT and corporate tax returns transmitted to ELSTER, E-Bilanz, the HGB annual financial statement (Jahresabschluss) and disclosure to the Unternehmensregister. It publishes a documented REST bookkeeping API with a public OpenAPI 3.1 schema, signed webhooks, a per-company sandbox, and a hosted MCP server (OAuth or API key) so Claude, ChatGPT and other AI agents can read and post to the books under GoBD controls.'
image: https://jahresabschluss.io/og-image.png
json_schemas:
- name: ApiInfo
  property_count: 15
  slug: jahresabschluss-io-api-info
- name: AusgangsrechnungAnlegen
  property_count: 35
  slug: jahresabschluss-io-ausgangsrechnung-anlegen
- name: BuchungAnlegen
  property_count: 16
  slug: jahresabschluss-io-buchung-anlegen
- name: Buchung
  property_count: 26
  slug: jahresabschluss-io-buchung
- name: EingangsrechnungBuchen
  property_count: 27
  slug: jahresabschluss-io-eingangsrechnung-buchen
- name: EuerVorschau
  property_count: 21
  slug: jahresabschluss-io-euer-vorschau
jsonld:
- class_count: 54
  name: Jahresabschluss Io Context
  property_count: 328
  slug: jahresabschluss-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at jahresabschluss.io over streamable HTTP requiring OAuth; 37 tools listed.
  name: Jahresabschluss.io Bookkeeping MCP Server
  slug: buchhaltung-jahresabschluss-io
modified: '2026-12-25'
name: Jahresabschluss.io
nav: Providers
network: true
overview: 'Jahresabschluss.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Accruals API, Afa Runs API, Annual Reports API, and 28 more. Tagged areas include Company, Accounting, Bookkeeping, Tax, and Germany.


  The Jahresabschluss.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Jahresabschluss.io''s developer surface includes changelog, sandbox, authentication, documentation, pricing, signup flow, support, and 35 more developer resources.'
plans:
- name: Jahresabschluss.io Plans Pricing
  plan_count: 3
  slug: jahresabschluss-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 3
  name: Jahresabschluss.io Rate Limits
  slug: jahresabschluss-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Jahresabschluss.io API Rules
  rule_count: 57
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 7
  slug: jahresabschluss-io-rules
scopes:
- name: Jahresabschluss.io Scopes
  scope_count: 6
  slug: jahresabschluss-io-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.88
      facet: regulatory
      mean: 15.1
      score: 47.6
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 56.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.96
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.1
    developer_ergonomics: 48.3
    discoverability: 85.0
    operational_transparency: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Jahresabschluss.io Authentication
  slug: jahresabschluss-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Jahresabschluss.io Domain Security
  slug: jahresabschluss-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jahresabschluss.io Vulnerability Disclosure
  slug: jahresabschluss-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: jahresabschluss-io-book-and-reverse-entry
  slug: jahresabschluss-io-book-and-reverse-entry
  url: https://artifacts.apis.io/jahresabschluss-io/skills/jahresabschluss-io-book-and-reverse-entry.md
- name: jahresabschluss-io-check-tax-filing
  slug: jahresabschluss-io-check-tax-filing
  url: https://artifacts.apis.io/jahresabschluss-io/skills/jahresabschluss-io-check-tax-filing.md
- name: jahresabschluss-io-read-trial-balance
  slug: jahresabschluss-io-read-trial-balance
  url: https://artifacts.apis.io/jahresabschluss-io/skills/jahresabschluss-io-read-trial-balance.md
slug: jahresabschluss-io
tags:
- Company
- Accounting
- Bookkeeping
- Tax
- Germany
- Financial Statements
- E-Invoicing
- MCP
- AI Agents
- Fintech
website: https://jahresabschluss.io/
---
