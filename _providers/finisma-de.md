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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Paulibytes UG (haftungsbeschränkt) Agentic Access
  operation_count: 20
  slug: finisma-de-agentic-access
  summary_line: 20 operations · 7 acting
api_count: 1
apis:
- baseURL: https://finisma.de/api/v1
  baseurl_source: declared
  description: Konto- und Abo-Status zum vorgelegten Credential.
  name: Paulibytes UG (haftungsbeschränkt) Konto API
  slug: finisma-de-konto-api
- baseURL: https://finisma.de/api/v1
  baseurl_source: declared
  description: Kontoauszüge, Kontoberichte und Avise (camt.052/053/054) sowie Gebührenabrechnungen (camt.086) prüfen und als JSON lesen, einzeln oder als ZIP.
  name: Paulibytes UG (haftungsbeschränkt) Kontoauszüge API
  slug: finisma-de-kontoausz-ge-api
- baseURL: https://finisma.de/api/v1
  baseurl_source: declared
  description: 'Geschäftspartner vor dem Rechnungsversand prüfen: USt-IdNr. live gegen VIES, Peppol-Erreichbarkeit per SML/SMP-Lookup. Kostenlos, Key nötig.'
  name: Paulibytes UG (haftungsbeschränkt) Partner Checks API
  slug: finisma-de-partner-checks-api
- baseURL: https://finisma.de/api/v1
  baseurl_source: declared
  description: E-Rechnungen prüfen, auslesen und erzeugen (ZUGFeRD/Factur-X, EN 16931).
  name: Paulibytes UG (haftungsbeschränkt) Rechnungen API
  slug: finisma-de-rechnungen-api
- baseURL: https://finisma.de/api/v1
  baseurl_source: declared
  description: The Selbstauskunft API from Paulibytes UG (haftungsbeschränkt) — 7 operation(s) for selbstauskunft.
  name: Paulibytes UG (haftungsbeschränkt) Selbstauskunft API
  slug: finisma-de-selbstauskunft-api
- baseURL: https://finisma.de/api/v1
  baseurl_source: declared
  description: Zahlungsdateien erzeugen (SEPA pain.001 und AXZ) und prüfen, BIC-Ermittlung und KI-gestützte Adress-Strukturierung für Auslandsüberweisungen.
  name: Paulibytes UG (haftungsbeschränkt) Zahlungsverkehr API
  slug: finisma-de-zahlungsverkehr-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/finisma-de/capabilities/finisma-de-capability-edges.yml
  title: Paulibytes UG (haftungsbeschränkt) Business Capability Map
  type: CapabilityMap
  url: capabilities/finisma-de-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/finisma-de/agentic-access/finisma-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finisma-de-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/finisma-de/rules/finisma-de-rules.yml
  title: ''
  type: Spectral
  url: rules/finisma-de-rules.yml
- group: design
  href: https://artifacts.apis.io/finisma-de/json-ld/finisma-de-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finisma-de-context.jsonld
- group: design
  href: https://artifacts.apis.io/finisma-de/vocabulary/finisma-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finisma-de-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/finisma-de/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/finisma-de/data-model/finisma-de-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finisma-de-data-model.yml
- group: auth
  href: https://artifacts.apis.io/finisma-de/security/finisma-de-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/finisma-de-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/finisma-de/errors/finisma-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finisma-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/finisma-de/conformance/finisma-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finisma-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finisma-de/llms/finisma-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finisma-de-llms.txt
- group: build
  href: https://artifacts.apis.io/finisma-de/mcp/finisma-de-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/finisma-de-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/finisma-de/mcp/finisma-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/finisma-de-mcp.yml
- group: auth
  href: https://artifacts.apis.io/finisma-de/well-known/finisma-de-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/finisma-de-security.txt
- group: agent
  href: https://artifacts.apis.io/finisma-de/well-known/finisma-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finisma-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/finisma-de/hosts/finisma-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finisma-de-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://finisma.de/blog
- group: auth
  href: https://artifacts.apis.io/finisma-de/scopes/finisma-de-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/finisma-de-scopes.yml
- group: auth
  href: https://artifacts.apis.io/finisma-de/authentication/finisma-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finisma-de-authentication.yml
- group: auth
  href: https://artifacts.apis.io/finisma-de/security/finisma-de-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/finisma-de-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/finisma-de/security/finisma-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finisma-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finisma.de/
created: '2026-11-08'
description: Finisma offers a free online ZUGFeRD (EN 16931) PDF invoice conversion service, allowing users to upload PDF invoices and receive validated ZUGFeRD-compliant PDFs. The platform, operated by Paulibytes UG, provides optional paid credits for watermark‑free conversions and a subscription for API and MCP access, enabling automated invoice processing for businesses and AI agents. Features include OCR extraction, automatic data validation, and a 5‑minute automatic deletion policy for uploaded files.
image: https://finisma.de/opengraph-image?ddfb3687b9f1b084
json_schemas:
- name: AddressStructureRequest
  property_count: 1
  slug: finisma-de-address-structure-request
- name: AddressStructureResponse
  property_count: 1
  slug: finisma-de-address-structure-response
- name: BankLookupResult
  property_count: 5
  slug: finisma-de-bank-lookup-result
- name: Invoice
  property_count: 33
  slug: finisma-de-invoice
- name: PaymentFileResult
  property_count: 4
  slug: finisma-de-payment-file-result
- name: PaymentRun
  property_count: 4
  slug: finisma-de-payment-run
jsonld:
- class_count: 10
  name: Finisma De Context
  property_count: 59
  slug: finisma-de-context
layout: provider
mcp_servers:
- description: Remote MCP server at finisma.de.
  name: Paulibytes UG (haftungsbeschränkt) MCP Server
  slug: finisma-de-mcp-yml
modified: '2026-11-08'
name: Paulibytes UG (haftungsbeschränkt)
nav: Providers
network: true
overview: 'Paulibytes UG (haftungsbeschränkt) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Konto API, Kontoauszüge API, Partner Checks API, and 3 more. Tagged areas include Company, Fintech, Invoices, PDF, and ZUGFeRD.


  The Paulibytes UG (haftungsbeschränkt) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Paulibytes UG (haftungsbeschränkt)''s developer surface includes engineering blog, authentication, and 20 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Paulibytes UG (haftungsbeschränkt) API Rules
  rule_count: 67
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 1
  slug: finisma-de-rules
scopes:
- name: Paulibytes UG (haftungsbeschränkt) Scopes
  scope_count: 2
  slug: finisma-de-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.14
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 70.7
    developer_ergonomics: 15.7
    discoverability: 85.0
    operational_transparency: 9.5
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Paulibytes UG (haftungsbeschränkt) Authentication
  slug: finisma-de-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Paulibytes UG (haftungsbeschränkt) Domain Security
  slug: finisma-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Paulibytes UG (haftungsbeschränkt) Vulnerability Disclosure
  slug: finisma-de-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: finisma-de-create-sepa-payment
  slug: finisma-de-create-sepa-payment
  url: https://artifacts.apis.io/finisma-de/skills/finisma-de-create-sepa-payment.md
- name: finisma-de-kontoauszuege-validate-then-parse
  slug: finisma-de-kontoauszuege-validate-then-parse
  url: https://artifacts.apis.io/finisma-de/skills/finisma-de-kontoauszuege-validate-then-parse.md
slug: finisma-de
tags:
- Company
- Fintech
- Invoices
- PDF
- ZUGFeRD
website: https://finisma.de/
---
