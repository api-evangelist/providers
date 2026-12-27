---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Listar Agentic Access
  operation_count: 20
  slug: listar-fr-agentic-access
  summary_line: 20 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.listar.fr
  baseurl_source: declared
  description: Création et révocation des clés API.
  name: Listar API Keys API
  slug: listar-fr-api-keys-api
- baseURL: https://api.listar.fr
  baseurl_source: declared
  description: 'Enrichir une entreprise : firmographics + contacts. Flux async (lancer puis poller), même logique que l’enrichissement personne.'
  name: Listar Company Enrichment API
  slug: listar-fr-company-enrichment-api
- baseURL: https://api.listar.fr
  baseurl_source: declared
  description: 'Construire une LISTE d’entreprises à partir d’un brief : registres, index firmographiques et web, puis un juge de pertinence. Flux async (lancer puis poller).'
  name: Listar Company Search API
  slug: listar-fr-company-search-api
- baseURL: https://api.listar.fr
  baseurl_source: declared
  description: Solde de crédit et historique.
  name: Listar Credit API
  slug: listar-fr-credit-api
- baseURL: https://api.listar.fr
  baseurl_source: declared
  description: 'Trouver les personnes qui occupent un poste, sans connaître leur entreprise : titre, lieu, séniorité, taille d’entreprise, ancienneté dans le poste. Flux async (lancer puis poller).'
  name: Listar People Search API
  slug: listar-fr-people-search-api
- baseURL: https://api.listar.fr
  baseurl_source: declared
  description: Enrichir une personne (téléphone, email, profils). Cœur de l’API - voir le flux async dans la description en haut.
  name: Listar Person Enrichment API
  slug: listar-fr-person-enrichment-api
- baseURL: https://api.listar.fr
  baseurl_source: declared
  description: 'Secret de signature des webhooks sortants (récupération / rotation). Chaque webhook envoyé sur votre `callbackUrl` porte un en-tête de signature `X-Listar-Signature: t=<timestamp>,v1=<hmac_sha256>`. L'
  name: Listar Webhooks API
  slug: listar-fr-webhooks-api
artifact_total: 21
asyncapis:
- description: ''
  name: Listar Fr Webhooks
  slug: listar-fr-webhooks
common:
- group: other
  href: https://artifacts.apis.io/listar-fr/capabilities/listar-fr-capability-edges.yml
  title: Listar Business Capability Map
  type: CapabilityMap
  url: capabilities/listar-fr-capability-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://listar.fr/fr/guides
- group: agent
  href: https://artifacts.apis.io/listar-fr/agentic-access/listar-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/listar-fr-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/listar-fr/plans/listar-fr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/listar-fr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/listar-fr/rules/listar-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/listar-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/listar-fr/json-ld/listar-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/listar-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/listar-fr/vocabulary/listar-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/listar-fr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/listar-fr/asyncapi/listar-fr-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/listar-fr-webhooks.yml
- group: design
  href: https://artifacts.apis.io/listar-fr/data-model/listar-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/listar-fr-data-model.yml
- group: design
  href: https://artifacts.apis.io/listar-fr/errors/listar-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/listar-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/listar-fr/conformance/listar-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/listar-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/listar-fr/llms/listar-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/listar-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/listar-fr/mcp/listar-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/listar-fr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/listar-fr/well-known/listar-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/listar-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/listar-fr/hosts/listar-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/listar-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/listar-fr/vendors/listar-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/listar-fr-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://listar.fr/fr/trust
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@listar-app/sdk
- group: start
  title: ''
  type: Login
  url: https://listar.fr/fr/signin
- group: company
  title: ''
  type: Blog
  url: https://listar.fr/fr/blog
- group: auth
  href: https://artifacts.apis.io/listar-fr/authentication/listar-fr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/listar-fr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/listar-fr/security/listar-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/listar-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://listar.fr/
- group: docs
  title: ''
  type: APIReference
  url: https://api.listar.fr/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://listar.fr/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://listar.fr/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://listar.fr/en/privacy-policy
created: '2026-11-17'
description: Listar provides B2B enrichment services, delivering verified contact information such as emails and phone numbers for companies and decision‑makers. Their platform integrates with LinkedIn, Chrome and Firefox extensions, and offers a ChatGPT plugin to enrich profiles in one click. Pricing is usage‑based, paying only for data found, with transparent credit costs. The service targets sales and marketing teams seeking accurate outreach data.
image: https://listar.fr/og-default.png
json_schemas:
- name: CompanyEnrichmentResult
  property_count: 35
  slug: listar-fr-company-enrichment-result
- name: FoundCompany
  property_count: 28
  slug: listar-fr-found-company
- name: FoundPerson
  property_count: 19
  slug: listar-fr-found-person
- name: PeopleSearchCriteria
  property_count: 9
  slug: listar-fr-people-search-criteria
- name: UnifiedSearchQuery
  property_count: 27
  slug: listar-fr-unified-search-query
- name: UnifiedSearchResponse
  property_count: 13
  slug: listar-fr-unified-search-response
jsonld:
- class_count: 20
  name: Listar Fr Context
  property_count: 165
  slug: listar-fr-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.listar.fr.
  name: Listar MCP Server
  slug: listar-fr-mcp-yml
modified: '2026-11-17'
name: Listar
nav: Providers
network: true
overview: 'Listar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including API Keys API, Company Enrichment API, Company Search API, and 4 more. Tagged areas include B2B, Data Enrichment, Sales, Marketing, and Data.


  The Listar catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Listar''s developer surface includes documentation, engineering blog, authentication, API reference, pricing, and 22 more developer resources.'
plans:
- name: Listar Plans Pricing
  plan_count: 1
  slug: listar-fr-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Listar API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 5
  slug: listar-fr-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.04
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 75.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/listar-fr/listar-fr-2026-12-08T224914.png
security:
- kind: authentication
  name: Listar Authentication
  slug: listar-fr-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Listar Domain Security
  slug: listar-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: listar-fr
tags:
- B2B
- Data Enrichment
- Sales
- Marketing
- Data
website: https://listar.fr/
---
