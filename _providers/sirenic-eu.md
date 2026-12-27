---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 78.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Sirenic Agentic Access
  operation_count: 125
  slug: sirenic-eu-agentic-access
  summary_line: 125 operations
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (streamable HTTP) over the same official French and European company-data routes: 77 tools such as search_french_companies, get_french_company_kyb_file, screen_san'
  name: Sirenic MCP Server
  slug: sirenic-mcp-server
- description: 'Agent2Agent JSON-RPC endpoint exposing the 116 paid routes as A2A skills (skill ids are the OpenAPI path templates) with the a2a-x402 v0.1 payment extension: a first SendMessage returns an input-requi'
  name: Sirenic A2A Agent
  slug: sirenic-a2a-agent
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Acheteur API from Sirenic — 1 operation(s) for acheteur.
  name: Sirenic Acheteur API
  phrasing_intents:
  - id: getV1AcheteurBySiretProfil
    intent: Get a French public buyer's procurement profile
    question: What does a French public buyer's procurement profile look like?
  phrasing_ops: 1
  slug: sirenic-eu-acheteur-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Association API from Sirenic — 2 operation(s) for association.
  name: Sirenic Association API
  phrasing_intents:
  - id: getV1AssociationByRna
    intent: Get a French association profile by RNA
    question: What is the title, purpose and registered office of a French association?
  - id: getV1AssociationByRnaAnnonces
    intent: List an association's JOAFE notices
    question: What creations, modifications and dissolutions has a French association had?
  phrasing_ops: 2
  slug: sirenic-eu-association-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Associations API from Sirenic — 1 operation(s) for associations.
  name: Sirenic Associations API
  phrasing_intents:
  - id: getV1AssociationsRecherche
    intent: Search French associations by name
    question: How do I find a French association by its name or RNA number?
  phrasing_ops: 1
  slug: sirenic-eu-associations-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Bodacc API from Sirenic — 1 operation(s) for bodacc.
  name: Sirenic Bodacc API
  phrasing_intents:
  - id: getV1BodaccRecherche
    intent: Search BODACC legal announcements
    question: Which companies entered insolvency proceedings in a French department this week?
  phrasing_ops: 1
  slug: sirenic-eu-bodacc-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Comparer API from Sirenic — 1 operation(s) for comparer.
  name: Sirenic Comparer API
  phrasing_intents:
  - id: getV1Comparer
    intent: Compare French companies side by side
    question: Can I compare several French companies' default risk and accounts in one call?
  phrasing_ops: 1
  slug: sirenic-eu-comparer-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  conformant_ops: 0
  description: The Demo API from Sirenic — 1 operation(s) for demo.
  name: Sirenic Demo API
  phrasing_intents:
  - id: getV1DemoEntreprise
    intent: Get demo company data for two SIRENs
    question: Can I look up demo company data for the two fixed SIRENs?
  phrasing_ops: 1
  slug: sirenic-eu-demo-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Dirigeant API from Sirenic — 1 operation(s) for dirigeant.
  name: Sirenic Dirigeant API
  phrasing_intents:
  - id: getV1DirigeantRecherche
    intent: Find French directors by surname
    question: Which French companies does a given director hold an office in?
  phrasing_ops: 1
  slug: sirenic-eu-dirigeant-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Documents API from Sirenic — 1 operation(s) for documents.
  name: Sirenic Documents API
  phrasing_intents:
  - id: getV1DocumentsByTypeById
    intent: Download an INPI registry company document
    question: Can I download the PDF of an official French company document from the RNE registry?
  phrasing_ops: 1
  slug: sirenic-eu-documents-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Entreprise API from Sirenic — 21 operation(s) for entreprise.
  name: Sirenic Entreprise API
  phrasing_intents:
  - id: getV1EntrepriseBySiren
    intent: Get a French company's full profile by SIREN
    question: What is the legal form, head office and officers of a French company?
  - id: getV1EntrepriseBySirenEtablissements
    intent: List a company's establishments (SIRET)
    question: Which branches and addresses does a French company have?
  - id: getV1EntrepriseBySirenAlertes
    intent: Get legal alerts from BODACC
    question: Has a French company been placed in insolvency or deregistered?
  - id: getV1EntrepriseBySirenContentieux
    intent: Get commercial-court decisions for a company
    question: What commercial-court decisions are linked to a French company?
  - id: getV1EntrepriseBySirenAccordsCollectifs
    intent: Get company-level collective agreements
    question: Which collective agreements apply to a French company?
  - id: getV1EntrepriseBySirenFinances
    intent: Get a company's filed financial data
    question: What are a French company's annual financial ratios?
  - id: getV1EntrepriseBySirenMarchesPublics
    intent: Get a company's French public contracts
    question: Which French public procurement contracts has a company won?
  - id: getV1EntrepriseBySirenConcurrentsMarches
    intent: Get rival contractors on public contracts
    question: Who are the other contractors on the same public procurement segments as a company?
  phrasing_ops: 21
  slug: sirenic-eu-entreprise-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Eu API from Sirenic — 70 operation(s) for eu.
  name: Sirenic Eu API
  phrasing_intents:
  - id: getV1EuRecherche
    intent: Search European companies across registers
    question: How do I find a company by name across the official European registers?
  - id: getV1EuEntrepriseByPaysById
    intent: Get a unified European company profile
    question: Can I get a single company's profile from its national register in a unified format?
  - id: getV1EuEntrepriseBEById
    intent: Get a Belgian company profile
    question: How do I look up a Belgian company by its KBO number?
  - id: getV1EuEntrepriseCHById
    intent: Get a Swiss company profile
    question: How do I look up a Swiss company by its Zefix UID?
  - id: getV1EuEntrepriseNOById
    intent: Get a Norwegian company profile
    question: How do I look up a Norwegian company by its organisasjonsnummer?
  - id: getV1EuEntrepriseCZById
    intent: Get a Czech company profile
    question: How do I look up a Czech company by its IČO?
  - id: getV1EuEntrepriseSKById
    intent: Get a Slovak company profile
    question: How do I look up a Slovak company by its IČO?
  - id: getV1EuEntrepriseFIById
    intent: Get a Finnish company profile
    question: How do I look up a Finnish company by its Y-tunnus?
  phrasing_ops: 70
  slug: sirenic-eu-eu-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Facturation API from Sirenic — 1 operation(s) for facturation.
  name: Sirenic Facturation API
  phrasing_intents:
  - id: getV1FacturationDossier
    intent: Verify a French supplier before paying
    question: Is a French supplier's VAT number valid and does it have a valid IBAN?
  phrasing_ops: 1
  slug: sirenic-eu-facturation-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Facture API from Sirenic — 1 operation(s) for facture.
  name: Sirenic Facture API
  phrasing_intents:
  - id: getV1FactureVerifier
    intent: Verify the identifiers on a French invoice
    question: Does the VAT number on a French invoice match the one computed from its SIREN?
  phrasing_ops: 1
  slug: sirenic-eu-facture-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  conformant_ops: 0
  description: The Healthz API from Sirenic — 1 operation(s) for healthz.
  name: Sirenic Healthz API
  phrasing_intents:
  - id: getHealthz
    intent: Check the service is up
    question: Is the Sirenic service up right now?
  phrasing_ops: 1
  slug: sirenic-eu-healthz-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Iban API from Sirenic — 1 operation(s) for iban.
  name: Sirenic Iban API
  phrasing_intents:
  - id: getV1IbanVerifierByIban
    intent: Check an IBAN's structure and bank
    question: Is this IBAN valid and does it point to a real bank?
  phrasing_ops: 1
  slug: sirenic-eu-iban-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Intelligence API from Sirenic — 1 operation(s) for intelligence.
  name: Sirenic Intelligence API
  phrasing_intents:
  - id: getV1IntelligenceBySiren
    intent: Get a company intelligence report
    question: Can I get a cross-referenced intelligence report for a French company by its SIREN?
  phrasing_ops: 1
  slug: sirenic-eu-intelligence-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Kyb API from Sirenic — 2 operation(s) for kyb.
  name: Sirenic Kyb API
  phrasing_intents:
  - id: getV1KybBatch
    intent: Look up 2 to 100 French companies in one call
    question: How do I get full KYB files for a portfolio of French companies at once?
  - id: getV1KybBySiren
    intent: Get the full KYB file for one French company
    question: Where do I get the full Know Your Business file for a single French company?
  phrasing_ops: 2
  slug: sirenic-eu-kyb-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  conformant_ops: 0
  description: The Lecture API from Sirenic — 1 operation(s) for lecture.
  name: Sirenic Lecture API
  phrasing_intents:
  - id: getV1Lecture
    intent: Read the provenance dictionary
    question: What does the provenance etat list contain?
  phrasing_ops: 1
  slug: sirenic-eu-lecture-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Marches API from Sirenic — 1 operation(s) for marches.
  name: Sirenic Marches API
  phrasing_intents:
  - id: getV1MarchesExpirations
    intent: Anticipate expiring French public tenders
    question: Which French public contracts are about to expire in a given department?
  phrasing_ops: 1
  slug: sirenic-eu-marches-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  conformant_ops: 0
  description: The Preview API from Sirenic — 1 operation(s) for preview.
  name: Sirenic Preview API
  phrasing_intents:
  - id: getPreviewEntreprise55203253400646
    intent: Get a free sample of a company profile
    question: Can I see a sample of the full company profile without paying?
  phrasing_ops: 1
  slug: sirenic-eu-preview-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Prospection API from Sirenic — 1 operation(s) for prospection.
  name: Sirenic Prospection API
  phrasing_intents:
  - id: getV1Prospection
    intent: Prospect French and European companies
    question: How do I find French companies in a given sector and department?
  phrasing_ops: 1
  slug: sirenic-eu-prospection-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  conformant_ops: 0
  description: The Provenance API from Sirenic — 1 operation(s) for provenance.
  name: Sirenic Provenance API
  phrasing_intents:
  - id: getV1ProvenanceRegistres
    intent: List provenance source codes
    question: What source codes can I use to look up company provenance?
  phrasing_ops: 1
  slug: sirenic-eu-provenance-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Rapport API from Sirenic — 1 operation(s) for rapport.
  name: Sirenic Rapport API
  phrasing_intents:
  - id: getV1RapportBySiren
    intent: Get a KYB PDF report for a company
    question: Can I get a formatted KYB file for a French company by its SIREN?
  phrasing_ops: 1
  slug: sirenic-eu-rapport-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Recherche API from Sirenic — 1 operation(s) for recherche.
  name: Sirenic Recherche API
  phrasing_intents:
  - id: getV1Recherche
    intent: Search French companies by name or SIREN
    question: How do I find a French company by its trading name?
  phrasing_ops: 1
  slug: sirenic-eu-recherche-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Regulateurs API from Sirenic — 1 operation(s) for regulateurs.
  name: Sirenic Regulateurs API
  phrasing_intents:
  - id: getV1RegulateursFrAlertes
    intent: Screen a French company against AMF alerts
    question: Is this French crypto investment site on the AMF scam blacklist?
  phrasing_ops: 1
  slug: sirenic-eu-regulateurs-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Reperer API from Sirenic — 1 operation(s) for reperer.
  name: Sirenic Reperer API
  phrasing_intents:
  - id: getV1Reperer
    intent: Detect company identifiers in text
    question: How do I find a company's SIREN, SIRET or VAT number in an email?
  phrasing_ops: 1
  slug: sirenic-eu-reperer-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Sanctions API from Sirenic — 1 operation(s) for sanctions.
  name: Sirenic Sanctions API
  phrasing_intents:
  - id: getV1SanctionsCheck
    intent: Screen a person or company against sanctions lists
    question: Is this person or company on the EU, UN, OFAC, UK, French or Swiss sanctions lists?
  phrasing_ops: 1
  slug: sirenic-eu-sanctions-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Score API from Sirenic — 1 operation(s) for score.
  name: Sirenic Score API
  phrasing_intents:
  - id: getV1ScoreDefaillanceBySiren
    intent: Score a French company's default risk
    question: What is the default-risk score for a French company?
  phrasing_ops: 1
  slug: sirenic-eu-score-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Secteur API from Sirenic — 1 operation(s) for secteur.
  name: Sirenic Secteur API
  phrasing_intents:
  - id: getV1SecteurByCodeNafBenchmarks
    intent: Get sector benchmarks for a NAF code
    question: What are the median revenue and EBITDA margin for a French NAF activity code?
  phrasing_ops: 1
  slug: sirenic-eu-secteur-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  conformant_ops: 0
  description: The Suggestions API from Sirenic — 1 operation(s) for suggestions.
  name: Sirenic Suggestions API
  phrasing_intents:
  - id: getV1Suggestions
    intent: Autocomplete a French company name to its SIREN
    question: How do I find a French company's SIREN from its name?
  phrasing_ops: 1
  slug: sirenic-eu-suggestions-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Surveillance API from Sirenic — 4 operation(s) for surveillance.
  name: Sirenic Surveillance API
  phrasing_intents:
  - id: getV1SurveillanceCreer
    intent: Create a company watchlist
    question: How do I monitor French companies for sanctions and procurement awards?
  - id: getV1SurveillanceByJeton
    intent: Check a watchlist's status
    question: What events has my watchlist accumulated?
  - id: getV1SurveillanceByJetonRenouveler
    intent: Renew a watchlist
    question: How do I extend a company watchlist?
  - id: getV1SurveillanceByJetonArreter
    intent: Stop and purge a watchlist
    question: How do I stop a company watchlist immediately?
  phrasing_ops: 4
  slug: sirenic-eu-surveillance-api
- baseURL: https://api.sirenic.eu
  baseurl_source: declared
  description: The Tva API from Sirenic — 1 operation(s) for tva.
  name: Sirenic Tva API
  phrasing_intents:
  - id: getV1TvaVerifierByNumero
    intent: Validate an EU VAT number
    question: Is a VAT number valid across the EU before I invoice or pay?
  phrasing_ops: 1
  slug: sirenic-eu-tva-api
artifact_total: 47
asyncapis:
- description: ''
  name: Sirenic Eu Webhooks
  slug: sirenic-eu-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/sirenic-eu/security/sirenic-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sirenic-eu-domain-security.yml
- group: other
  href: https://artifacts.apis.io/sirenic-eu/capabilities/sirenic-eu-capability-edges.yml
  title: Sirenic Business Capability Map
  type: CapabilityMap
  url: capabilities/sirenic-eu-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://api.sirenic.eu/articles
- group: company
  title: ''
  type: Website
  url: https://sirenic.eu/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.sirenic.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://api.sirenic.eu/api
- group: docs
  title: ''
  type: APIReference
  url: https://api.sirenic.eu/api
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/sirenic-eu/sirenic-examples
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sirenic-eu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.sirenic.eu/confidentialite
- group: commercial
  title: ''
  type: LegalNotice
  url: https://api.sirenic.eu/mentions-legales
- group: operate
  title: 'contact@sirenic.eu (security.txt Contact; GDPR: rgpd@sirenic.eu)'
  type: Support
  url: mailto:contact@sirenic.eu
- group: agent
  href: https://artifacts.apis.io/sirenic-eu/llms/sirenic-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sirenic-eu-llms.txt
- group: agent
  title: provider-hosted llms.txt
  type: LLMsTxt
  url: https://api.sirenic.eu/llms.txt
- group: agent
  href: https://artifacts.apis.io/sirenic-eu/well-known/sirenic-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sirenic-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/sirenic-eu/well-known/sirenic-eu-api-catalog.json
  title: /.well-known/api-catalog (RFC 9727, verbatim)
  type: APICatalog
  url: well-known/sirenic-eu-api-catalog.json
- group: auth
  href: https://artifacts.apis.io/sirenic-eu/well-known/sirenic-eu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sirenic-eu-security.txt
- group: other
  href: https://artifacts.apis.io/sirenic-eu/well-known/sirenic-eu-robots.txt
  title: 'robots.txt with Content-Signal: search=yes, ai-input=yes, ai-train=yes'
  type: ContentSignal
  url: well-known/sirenic-eu-robots.txt
- group: auth
  href: https://artifacts.apis.io/sirenic-eu/well-known/sirenic-eu-oauth-authorization-server.json
  title: ''
  type: OAuthAuthorizationServer
  url: well-known/sirenic-eu-oauth-authorization-server.json
- group: auth
  href: https://artifacts.apis.io/sirenic-eu/well-known/sirenic-eu-oauth-protected-resource.json
  title: ''
  type: OAuthProtectedResource
  url: well-known/sirenic-eu-oauth-protected-resource.json
- group: other
  href: https://artifacts.apis.io/sirenic-eu/well-known/sirenic-eu-x402.json
  title: /.well-known/x402 discovery document (v2, resource-server)
  type: X402
  url: well-known/sirenic-eu-x402.json
- group: build
  href: https://artifacts.apis.io/sirenic-eu/packages/sirenic-eu-packages.yml
  title: ''
  type: Packages
  url: packages/sirenic-eu-packages.yml
- group: build
  href: https://artifacts.apis.io/sirenic-eu/packages/sirenic-eu-packages.yml
  title: ''
  type: SDKs
  url: packages/sirenic-eu-packages.yml
- group: agent
  href: https://artifacts.apis.io/sirenic-eu/mcp/sirenic-eu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sirenic-eu-mcp.yml
- group: other
  href: https://artifacts.apis.io/sirenic-eu/a2a/sirenic-eu-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sirenic-eu-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sirenic-eu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/sirenic-eu/authentication/sirenic-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sirenic-eu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sirenic-eu/scopes/sirenic-eu-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sirenic-eu-scopes.yml
- group: design
  href: https://artifacts.apis.io/sirenic-eu/conformance/sirenic-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sirenic-eu-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sirenic-eu/conformance/sirenic-eu-conformance.yml
  title: GDPR posture, Etalab 2.0 licence, RFC 8414/9728/9727/9116 + x402/MCP/A2A conformance
  type: Compliance
  url: conformance/sirenic-eu-conformance.yml
- group: design
  href: https://artifacts.apis.io/sirenic-eu/errors/sirenic-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sirenic-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sirenic-eu/lifecycle/sirenic-eu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sirenic-eu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sirenic-eu/conventions/sirenic-eu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sirenic-eu-conventions.yml
- group: operate
  href: https://artifacts.apis.io/sirenic-eu/rate-limits/sirenic-eu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sirenic-eu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sirenic-eu/plans/sirenic-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sirenic-eu-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/sirenic-eu/sandbox/sirenic-eu-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sirenic-eu-sandbox.yml
- group: design
  href: https://artifacts.apis.io/sirenic-eu/data-model/sirenic-eu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sirenic-eu-data-model.yml
- group: design
  href: https://artifacts.apis.io/sirenic-eu/asyncapi/sirenic-eu-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sirenic-eu-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/sirenic-eu/agentic-access/sirenic-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sirenic-eu-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/sirenic-eu/mcp/sirenic-eu-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sirenic-eu-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/sirenic-eu/regulatory/sirenic-eu-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/sirenic-eu-regulatory-posture.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://api.sirenic.eu/confidentialite
- group: operate
  title: ''
  type: IncidentNotification
  url: https://api.sirenic.eu/confidentialite
- group: other
  title: ''
  type: Subprocessors
  url: https://api.sirenic.eu/confidentialite
- group: other
  href: https://artifacts.apis.io/sirenic-eu/overlays/sirenic-eu-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sirenic-eu-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/sirenic-eu/privacy/sirenic-eu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sirenic-eu-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://sirenic.eu/.well-known/agent-skills/index.json
created: '2026-09-19'
description: Sirenic is a French pay-per-call API for official company data across France and Europe, built for AI agents. It serves company search and profiles by SIREN/SIRET from INSEE Sirene and INPI RNE, establishments, officers, filed accounts and ratios, BODACC legal alerts, a default-risk score, sanctions screening against six official lists, KYB dossiers, live VIES VAT and IBAN checks with a ready-to-invoice verdict for the 2026 French e-invoicing mandate, public-procurement records, watchlists with Ed25519-signed webhooks, and profiles, accounts and events from thirteen European registers plus LEI/GLEIF groups. Every /v1 route is a GET priced per call ($0.002 to $1.00) and paid either through the x402 protocol in USDC or EURC on Base with no account, or with an srn_live_ API key and prepaid euro credits. It publishes an OpenAPI 3.1, llms.txt, an RFC 9727 api-catalog, an MCP server, an A2A agent card, x402 discovery and OAuth metadata from api.sirenic.eu.
finops:
- has_sources: true
  method: derived
  name: Sirenic Finops
  primary_unit: appels
  service_category: ''
  slug: sirenic-eu-finops
  template: false
layout: provider
mcp_servers:
- description: Can you safely invoice or pay this company? Verify a supplier before payment in one call — legal identity, VAT checked live against VIES, IBAN form-checked with its bank identified from official regis
  name: Sirenic MCP Server
  slug: sirenic
modified: '2026-10-06'
name: Sirenic
nav: Providers
network: true
overview: 'Sirenic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Acheteur API, Association API, Associations API, and 30 more. Tagged areas include Company Data, Business Registry, KYB, Sanctions Screening, and Financial Data.


  The Sirenic catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Sirenic''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, authentication, sandbox, and 40 more developer resources.'
plans:
- name: Sirenic Plans Pricing
  plan_count: 5
  slug: sirenic-eu-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: Sirenic Rate Limits
  slug: sirenic-eu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Sirenic API Rules
  rule_count: 53
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 9
  slug: sirenic-eu-rules
scopes:
- name: Sirenic Scopes
  scope_count: 1
  slug: sirenic-eu-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 62.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.18
      facet: regulatory
      mean: 13.3
      score: 47.8
      weight: 0.15
    base: 57.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.42
  coverage:
    artifact_dirs: 38
    catalog_earned: 62.5
    catalog_earned_first_party: 20.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 65.9
    developer_ergonomics: 71.5
    discoverability: 71.7
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 62.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 31
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 47.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/sirenic-eu/sirenic-eu-2026-10-11T125931.png
security:
- kind: authentication
  name: Sirenic Authentication
  slug: sirenic-eu-authentication
  summary_line: x402 payment (no credential)/apiKey/http bearer/oauth2 (MCP connector only) · 4 schemes
- kind: domain-security
  name: Sirenic Domain Security
  slug: sirenic-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: Build a KYB decision file for a French company
  slug: sirenic-eu-kyb-dossier
  url: https://artifacts.apis.io/sirenic-eu/skills/sirenic-eu-kyb-dossier.md
- name: Monitor a customer or supplier portfolio for legal events
  slug: sirenic-eu-monitor-portfolio
  url: https://artifacts.apis.io/sirenic-eu/skills/sirenic-eu-monitor-portfolio.md
- name: Pay for a Sirenic call with x402 (or an API key) and verify the response
  slug: sirenic-eu-pay-per-call-x402
  url: https://artifacts.apis.io/sirenic-eu/skills/sirenic-eu-pay-per-call-x402.md
- name: Verify a French or European supplier before paying an invoice
  slug: sirenic-eu-verify-supplier-before-payment
  url: https://artifacts.apis.io/sirenic-eu/skills/sirenic-eu-verify-supplier-before-payment.md
slug: sirenic-eu
tags:
- Company Data
- Business Registry
- KYB
- Sanctions Screening
- Financial Data
- Credit Risk
- VAT Validation
- IBAN Validation
- E-Invoicing
- Public Procurement
- Open Data
- France
- Europe
- x402
- Agentic Commerce
- MCP
- A2A
- Company
website: https://sirenic.eu/
---
