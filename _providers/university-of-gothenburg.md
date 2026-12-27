---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 0
  name: University of Gothenburg Agentic Access
  operation_count: 148
  slug: university-of-gothenburg-agentic-access
  summary_line: 148 operations · 42 acting
api_count: 7
apis:
- description: 'The HAL+JSON REST API of the same repository, on the same University host. Verified live 2026-09-01: anonymous GET https://gupea.ub.gu.se/server/api returned HTTP 200 application/hal+json, 8,531 bytes'
  name: GUPEA DSpace 8 REST API
  slug: gupea-dspace-rest
- description: The University's own Shibboleth identity provider, entityID https://idp3.it.gu.se/idp/shibboleth, which resolved directly to HTTP 200 on 2026-09-01 and is also published as signed metadata through the
  name: Shibboleth Identity Provider — SAML 2.0 Metadata
  slug: shibboleth-idp
- description: 'A second University of Gothenburg entity registered in the SWAMID aggregate, entityID http://idp.auth.gu.se/adfs/services/trust, DisplayName "University of Gothenburg (ADFS)" / "Göteborgs Universitet '
  name: Microsoft AD FS Identity Provider (SWAMID entity)
  slug: adfs-idp
- description: 'REGISTRY MEMBERSHIP, recorded as a fact about the institution, with no registry contract stored. The University''s Språkbanken Text unit is a live DataCite repository registrant: https://api.datacite.o'
  name: DataCite DOI Registration (client SND.SPRKB, via the Swedish National Data Service)
  slug: datacite-registration
- description: 'REGISTRY MEMBERSHIP, recorded as a fact about the institution. Two Crossref member records carry the primary name "University of Gothenburg", both returning HTTP 200 on 2026-09-01: member 36737 with D'
  name: Crossref Membership (members 36737 and 51378)
  slug: crossref-membership
- description: The Quality of Government Institute at the University of Gothenburg publishes open-access governance datasets (Standard, Basic, OECD, EU Regional and original datasets) as direct file downloads in CSV
  name: Quality of Government (QoG) Open Data
  slug: qog-data
- description: TENANT RELATIONSHIP, recorded with no contract stored. The staff portal at medarbetarportalen.gu.se redirects to login.microsoftonline.com with Entra tenant id 0798ed31-f5b0-4935-863c-73ee2505806e and
  name: Microsoft 365 / Entra ID Tenancy (medarbetarportalen.gu.se)
  slug: microsoft-365-tenancy
- baseURL: https://ws.spraakbanken.gu.se/ws/sparv/v3
  baseurl_source: contract
  conformant_ops: 1
  description: '### Queries for Annotating Texts The default query for the text analysis can be sent as GET or POST requests. The latter can be useful for longer texts. In both cases the response is a JSON object con'
  name: University of Gothenburg Analysis API
  slug: university-of-gothenburg-analysis-api
- baseURL: https://ws.spraakbanken.gu.se/ws/metadata/v3
  baseurl_source: contract
  conformant_ops: 0
  description: Endpoints for managing the metadata cache
  name: University of Gothenburg Cache management API
  slug: university-of-gothenburg-cache-management-api
- baseURL: https://ws.spraakbanken.gu.se/ws/sparv/v3
  baseurl_source: contract
  description: Calls for removing builds.
  name: University of Gothenburg Cleanup API
  slug: university-of-gothenburg-cleanup-api
- baseURL: https://ws.spraakbanken.gu.se/ws/korp/v8
  baseurl_source: declared
  conformant_ops: 1
  description: The Concordance API from University of Gothenburg — 2 operation(s) for concordance.
  name: University of Gothenburg Concordance API
  slug: university-of-gothenburg-concordance-api
- baseURL: https://ws.spraakbanken.gu.se/ws/korp/v8
  baseurl_source: declared
  description: The Config API from University of Gothenburg — 1 operation(s) for config.
  name: University of Gothenburg Config API
  slug: university-of-gothenburg-config-api
- baseURL: https://ws.spraakbanken.gu.se/ws/korp/v8
  baseurl_source: declared
  description: The Count API from University of Gothenburg — 1 operation(s) for count.
  name: University of Gothenburg Count API
  slug: university-of-gothenburg-count-api
- baseURL: https://ws.spraakbanken.gu.se/ws/korp/v8
  baseurl_source: declared
  description: The Editing API from University of Gothenburg — 5 operation(s) for editing.
  name: University of Gothenburg Editing API
  slug: university-of-gothenburg-editing-api
- baseURL: https://ws.spraakbanken.gu.se/ws/sparv/v3
  baseurl_source: contract
  description: File upload and download.
  name: University of Gothenburg Files API
  slug: university-of-gothenburg-files-api
- baseURL: https://ws.spraakbanken.gu.se/ws/sparv/v3
  baseurl_source: contract
  conformant_ops: 0
  description: The General API from University of Gothenburg — 2 operation(s) for general.
  name: University of Gothenburg General API
  slug: university-of-gothenburg-general-api
- baseURL: https://ws.spraakbanken.gu.se/ws/korp/v8
  baseurl_source: declared
  description: The History API from University of Gothenburg — 4 operation(s) for history.
  name: University of Gothenburg History API
  slug: university-of-gothenburg-history-api
- baseURL: https://ws.spraakbanken.gu.se/ws/korp/v8
  baseurl_source: declared
  conformant_ops: 2
  description: The Information API from University of Gothenburg — 3 operation(s) for information.
  name: University of Gothenburg Information API
  slug: university-of-gothenburg-information-api
- baseURL: https://ws.spraakbanken.gu.se/ws/mink/v3
  baseurl_source: contract
  description: Routes for managing corpus resources with Sparv.
  name: University of Gothenburg Manage Corpora API
  slug: university-of-gothenburg-manage-corpora-api
- baseURL: https://ws.spraakbanken.gu.se/ws/mink/v3
  baseurl_source: contract
  description: Routes for managing lexicon resources with Karp.
  name: University of Gothenburg Manage Lexicons API
  slug: university-of-gothenburg-manage-lexicons-api
- baseURL: https://ws.spraakbanken.gu.se/ws/mink/v3
  baseurl_source: contract
  description: Routes for creating, uploading, and downloading metadata resources.
  name: University of Gothenburg Manage Metadata API
  slug: university-of-gothenburg-manage-metadata-api
- baseURL: https://ws.spraakbanken.gu.se/ws/mink/v3
  baseurl_source: contract
  description: Routes for listing and getting information about all resources, regardless of type.
  name: University of Gothenburg Manage Resources API
  slug: university-of-gothenburg-manage-resources-api
- baseURL: https://ws.spraakbanken.gu.se/ws/metadata/v3
  baseurl_source: contract
  conformant_ops: 4
  description: Endpoints for retrieving metadata about resources
  name: University of Gothenburg Metadata retrieval API
  slug: university-of-gothenburg-metadata-retrieval-api
- baseURL: https://gupea.ub.gu.se/server/oai/request
  baseurl_source: declared
  description: Open Archives Initiative Protocol for Metadata Harvesting 2.0
  name: University of Gothenburg OAI PMH API
  slug: university-of-gothenburg-oai-pmh-api
- baseURL: https://ws.spraakbanken.gu.se/ws/korp/v8
  baseurl_source: declared
  description: API calls here are not part of Karp's basic functionality and may be tailored for a specific resource.
  name: University of Gothenburg Plugins API
  slug: university-of-gothenburg-plugins-api
- baseURL: https://ws.spraakbanken.gu.se/ws/korp/v8
  baseurl_source: declared
  description: The Resources API from University of Gothenburg — 3 operation(s) for resources.
  name: University of Gothenburg Resources API
  slug: university-of-gothenburg-resources-api
- baseURL: https://ws.spraakbanken.gu.se/ws/korp/v8
  baseurl_source: declared
  description: The Search API from University of Gothenburg — 1 operation(s) for search.
  name: University of Gothenburg Search API
  slug: university-of-gothenburg-search-api
- baseURL: https://ws.spraakbanken.gu.se/ws/korp/v8
  baseurl_source: declared
  description: Searching is the main way to get data from Karp. If a query string is given, an actual search will be done, otherwise all entries in the resource will be returned. - Use [`/query`](#tag/Searching/oper
  name: University of Gothenburg Searching API
  slug: university-of-gothenburg-searching-api
- baseURL: https://ws.spraakbanken.gu.se/ws/mink/v3
  baseurl_source: contract
  description: Routes for managing information about the authenticated user and admin mode status.
  name: University of Gothenburg User Management API
  slug: university-of-gothenburg-user-management-api
- baseURL: https://ws.spraakbanken.gu.se/ws/korp/v8
  baseurl_source: declared
  description: The Word Picture API from University of Gothenburg — 2 operation(s) for word picture.
  name: University of Gothenburg Word Picture API
  slug: university-of-gothenburg-word-picture-api
- baseURL: https://gupea.ub.gu.se/server/api
  baseurl_source: declared
  description: The Entries API from University of Gothenburg, for entries.
  name: University of Gothenburg Entries API
  slug: university-of-gothenburg-entries-api
- baseURL: https://gupea.ub.gu.se/server/api
  baseurl_source: declared
  description: The Inflectionrules API from University of Gothenburg, for inflectionrules.
  name: University of Gothenburg Inflectionrules API
  slug: university-of-gothenburg-inflectionrules-api
- baseURL: https://gupea.ub.gu.se/server/api
  baseurl_source: declared
  description: '## Query DSL ### Query operators - `contains|<field>|<string>` Find all entries where the field <field> contains <string>. More premissive than equals. - `endswith|<field>|<string>` Find all entries w'
  name: University of Gothenburg Querying API
  slug: university-of-gothenburg-querying-api
- baseURL: https://ws.spraakbanken.gu.se/ws/mink/v3
  baseurl_source: declared
  conformant_ops: 0
  description: Endpoints for API documentation
  name: University of Gothenburg Documentation API
  slug: university-of-gothenburg-documentation-api
- baseURL: https://ws.spraakbanken.gu.se/ws/korp/v8
  baseurl_source: declared
  description: The Misc API from University of Gothenburg, for misc.
  name: University of Gothenburg Misc API
  slug: university-of-gothenburg-misc-api
- baseURL: https://gupea.ub.gu.se/server/api
  baseurl_source: declared
  description: The Statistics API from University of Gothenburg, for statistics.
  name: University of Gothenburg Statistics API
  slug: university-of-gothenburg-statistics-api
artifact_total: 71
common:
- group: design
  href: https://artifacts.apis.io/university-of-gothenburg/conventions/university-of-gothenburg-conventions.yml
  title: ''
  type: Conventions
  url: conventions/university-of-gothenburg-conventions.yml
- group: build
  href: https://artifacts.apis.io/university-of-gothenburg/packages/university-of-gothenburg-packages.yml
  title: ''
  type: SDKs
  url: packages/university-of-gothenburg-packages.yml
- group: build
  href: https://artifacts.apis.io/university-of-gothenburg/packages/university-of-gothenburg-packages.yml
  title: ''
  type: Packages
  url: packages/university-of-gothenburg-packages.yml
- group: agent
  href: https://artifacts.apis.io/university-of-gothenburg/agentic-access/university-of-gothenburg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/university-of-gothenburg-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/university-of-gothenburg/rules/university-of-gothenburg-rules.yml
  title: ''
  type: Spectral
  url: rules/university-of-gothenburg-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-gothenburg/vocabulary/university-of-gothenburg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-gothenburg-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/university-of-gothenburg/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/university-of-gothenburg/data-model/university-of-gothenburg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/university-of-gothenburg-data-model.yml
- group: design
  href: https://artifacts.apis.io/university-of-gothenburg/errors/university-of-gothenburg-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/university-of-gothenburg-problem-types.yml
- group: other
  href: https://artifacts.apis.io/university-of-gothenburg/overlays/university-of-gothenburg-concordance-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/university-of-gothenburg-concordance-api-certification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/university-of-gothenburg/hosts/university-of-gothenburg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/university-of-gothenburg-hosts.yml
- group: build
  href: https://artifacts.apis.io/university-of-gothenburg/integrations/university-of-gothenburg-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/university-of-gothenburg-integration-edges.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.gu.se/en/news/new-method-for-producing-large-graphene-crystals
- group: company
  title: ''
  type: Website
  url: https://www.gu.se/en
- group: docs
  title: ''
  type: APIReference
  url: https://ws.spraakbanken.gu.se/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://spraakbanken.gu.se/en/resources
- group: other
  title: ''
  type: ResearchRepository
  url: https://gupea.ub.gu.se/
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp3.it.gu.se/idp/shibboleth
- group: other
  title: ''
  type: OpenData
  url: https://www.gu.se/en/quality-government/qog-data/data-downloads
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.gu.se/en/study-in-gothenburg/programs-and-courses
- group: build
  title: ''
  type: GitHub
  url: https://github.com/spraakbanken
- group: build
  title: ''
  type: GitHub
  url: https://github.com/bcfgothenburg
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-gothenburg/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gu.se/en/about-the-website/processing-personal-data
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gu.se/en/about-the-university-of-gothenburg/organisation/policy-rules-and-plans
- group: operate
  title: ''
  type: Support
  url: https://www.gu.se/en/contact
- group: docs
  href: https://artifacts.apis.io/university-of-gothenburg/openapi/_original/university-of-gothenburg-korp-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/university-of-gothenburg-korp-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/university-of-gothenburg/openapi/_ae-authored/university-of-gothenburg-gupea-oai-pmh-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_ae-authored/university-of-gothenburg-gupea-oai-pmh-openapi.yml
- group: docs
  href: https://artifacts.apis.io/university-of-gothenburg/json-schema/university-of-gothenburg-sbx-resource.json
  title: ''
  type: JSONSchema
  url: json-schema/university-of-gothenburg-sbx-resource.json
- group: docs
  href: https://artifacts.apis.io/university-of-gothenburg/json-schema/university-of-gothenburg-korp-info.json
  title: ''
  type: JSONSchema
  url: json-schema/university-of-gothenburg-korp-info.json
- group: build
  href: https://artifacts.apis.io/university-of-gothenburg/examples/README.md
  title: ''
  type: Examples
  url: examples/README.md
- group: design
  href: https://artifacts.apis.io/university-of-gothenburg/errors/university-of-gothenburg-errors.yml
  title: ''
  type: Errors
  url: errors/university-of-gothenburg-errors.yml
- group: design
  href: https://artifacts.apis.io/university-of-gothenburg/conformance/university-of-gothenburg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-gothenburg-conformance.yml
- group: design
  href: https://artifacts.apis.io/university-of-gothenburg/vocabulary/university-of-gothenburg-oai-metadata-formats-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-gothenburg-oai-metadata-formats-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/university-of-gothenburg/rules/university-of-gothenburg-rules.yml
  title: ''
  type: Rules
  url: rules/university-of-gothenburg-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-gothenburg/json-ld/university-of-gothenburg-organization.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-gothenburg-organization.jsonld
- group: design
  href: https://artifacts.apis.io/university-of-gothenburg/json-ld/university-of-gothenburg-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-gothenburg-context.jsonld
- group: auth
  href: https://artifacts.apis.io/university-of-gothenburg/security/university-of-gothenburg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-gothenburg-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-gothenburg/plans/university-of-gothenburg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-gothenburg-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-gothenburg/rate-limits/university-of-gothenburg-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-gothenburg-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-gothenburg/finops/university-of-gothenburg-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-gothenburg-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-gothenburg/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/university-of-gothenburg/privacy/university-of-gothenburg-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-gothenburg-privacy-policy.yml
created: '2026-06-03'
description: 'The University of Gothenburg (Göteborgs universitet) is a public research university in Sweden, founded in 1891, with roughly 37,000 students and 6,000 employees. Its programmable footprint is larger and more genuinely its own than the June 2026 profile of this repository recorded, and it is concentrated in one place: Språkbanken Text, the Swedish Language Bank''s text division at the Department of Swedish, Multilingualism, Language Technology. Språkbanken publishes SIX OpenAPI documents from a single documentation index at ws.spraakbanken.gu.se/docs — Korp (corpus concordance search over 1,133 corpora), Karp v7 and Karp search v1 (lexical resources), Mink (upload, annotate and publish your own corpus), Sparv (the annotation pipeline as a job service) and the Språkbanken Text Metadata API (a 1,499-resource catalogue with BibTeX export). All six run on University of Gothenburg hosts, carry sb-info@svenska.gu.se as contact, and answered anonymous requests with HTTP 200 on 2026-09-01.
  The Gothenburg University Library separately operates GUPEA on DSpace 8.3, exposing both an OAI-PMH 2.0 harvesting endpoint (fourteen metadata formats, including the Swedish national uppsok thesis profile) and a HAL+JSON REST API on gupea.ub.gu.se. The University also runs its own Shibboleth SAML 2.0 identity provider, published as machine-readable metadata through SWAMID and eduGAIN. What is thin here is PRODUCT, not surface. There is no central developer portal, no API programme, no changelog, no status page, no rate-limit signal, no support channel and no documented credential-issuance route for any of the write surfaces. Five of the six contracts declare a security scheme and not one explains how to obtain a credential; two of them publish relative servers[] and no contact at all. This is a research unit''s engineering that happens to be excellent, published without any of the institutional scaffolding that would make it findable. Everything else that looks like a University of Gothenburg
  API is a relationship rather than a contract — DOI registration with DataCite through the Swedish National Data Service and with Crossref directly, a Microsoft Entra tenancy on medarbetarportalen.gu.se — and those are recorded here with x-operator and no vendor contract stored.'
examples:
- key_count: 6
  name: University of Gothenburg Gupea Dspace Rest Root Example
  slug: university-of-gothenburg-gupea-dspace-rest-root-example
- key_count: 4
  name: University of Gothenburg Karp Search Config Example
  slug: university-of-gothenburg-karp-search-config-example
- key_count: 6
  name: University of Gothenburg Korp Info Example
  slug: university-of-gothenburg-korp-info-example
- key_count: 3
  name: University of Gothenburg Metadata List Ids Example
  slug: university-of-gothenburg-metadata-list-ids-example
- key_count: 7
  name: University of Gothenburg Mink Info Example
  slug: university-of-gothenburg-mink-info-example
- key_count: 2
  name: University of Gothenburg Sparv Ping Example
  slug: university-of-gothenburg-sparv-ping-example
finops:
- has_sources: true
  method: generated
  name: University of Gothenburg Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-gothenburg-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-gothenburg.png
json_schemas:
- name: EntriesByIdResponse
  property_count: 2
  slug: university-of-gothenburg-entries-by-id-response
- name: EntryPreviewResponse
  property_count: 1
  slug: university-of-gothenburg-entry-preview-response
- name: EntryPreview
  property_count: 1
  slug: university-of-gothenburg-entry-preview
- name: ExportsResponse
  property_count: 7
  slug: university-of-gothenburg-exports-response
- name: IdAvailabilityResponse
  property_count: 2
  slug: university-of-gothenburg-id-availability-response
- name: InfoResponse
  property_count: 8
  slug: university-of-gothenburg-info-response
- name: Korp /info response
  property_count: 5
  slug: university-of-gothenburg-korp-info
- name: LanguagesResponse
  property_count: 6
  slug: university-of-gothenburg-languages-response
- name: QueryResponse
  property_count: 3
  slug: university-of-gothenburg-query-response
- name: QueryStatsResponse
  property_count: 2
  slug: university-of-gothenburg-query-stats-response
- name: ReturnCodesResponse
  property_count: 6
  slug: university-of-gothenburg-return-codes-response
- name: Språkbanken Text resource (corpus / lexicon / model / analysis / utility)
  property_count: 18
  slug: university-of-gothenburg-sbx-resource
- name: SchemaResponse
  property_count: 6
  slug: university-of-gothenburg-schema-response
- name: StatisticsDto
  property_count: 2
  slug: university-of-gothenburg-statistics-dto
- name: Time
  property_count: 0
  slug: university-of-gothenburg-time
jsonld:
- class_count: 23
  name: University Of Gothenburg Context
  property_count: 3
  slug: university-of-gothenburg-context
- class_count: 0
  name: University Of Gothenburg Organization Context
  property_count: 0
  slug: university-of-gothenburg-organization
layout: provider
modified: '2026-09-16'
name: University of Gothenburg
nav: Providers
network: true
overview: 'University of Gothenburg publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Analysis API, Cache management API, Cleanup API, and 33 more. Tagged areas include University, Higher Education, Education, Sweden, and Research.


  The University of Gothenburg catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  University of Gothenburg''s developer surface includes API reference, documentation, GitHub presence, support, code examples, and 38 more developer resources.'
plans:
- name: University of Gothenburg Plans Pricing
  plan_count: 2
  slug: university-of-gothenburg-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: University of Gothenburg Rate Limits
  slug: university-of-gothenburg-rate-limits
rules:
- authorship: generated
  effective_rule_count: 7
  extends: []
  name: University of Gothenburg API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 5
  slug: university-of-gothenburg-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.5
      facet: regulatory
      mean: 18.4
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 40.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.66
  coverage:
    artifact_dirs: 40
    catalog_earned: 63.5
    catalog_earned_first_party: 5.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 40.9
    contract_quality: 68.6
    developer_ergonomics: 29.7
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 60.0
      derived: 2
      marker_coverage: 30.0
      total: 30
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/university-of-gothenburg/university-of-gothenburg-2026-06-20T200152.png
security:
- kind: authentication
  name: University of Gothenburg Authentication
  slug: university-of-gothenburg-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: University of Gothenburg Domain Security
  slug: university-of-gothenburg-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 5
skills:
- name: university-of-gothenburg-admin-mode-management
  slug: university-of-gothenburg-admin-mode-management
  url: https://artifacts.apis.io/university-of-gothenburg/skills/university-of-gothenburg-admin-mode-management.md
- name: university-of-gothenburg-editing-create-and-preview-entry
  slug: university-of-gothenburg-editing-create-and-preview-entry
  url: https://artifacts.apis.io/university-of-gothenburg/skills/university-of-gothenburg-editing-create-and-preview-entry.md
- name: university-of-gothenburg-files-upload-download
  slug: university-of-gothenburg-files-upload-download
  url: https://artifacts.apis.io/university-of-gothenburg/skills/university-of-gothenburg-files-upload-download.md
- name: university-of-gothenburg-manage-corpora
  slug: university-of-gothenburg-manage-corpora
  url: https://artifacts.apis.io/university-of-gothenburg/skills/university-of-gothenburg-manage-corpora.md
- name: university-of-gothenburg-manage-lexicons-create-and-run
  slug: university-of-gothenburg-manage-lexicons-create-and-run
  url: https://artifacts.apis.io/university-of-gothenburg/skills/university-of-gothenburg-manage-lexicons-create-and-run.md
slug: university-of-gothenburg
tags:
- University
- Higher Education
- Education
- Sweden
- Research
- Research Data
- Research Repository
- Open Data
- Library
- OAI-PMH
- Identity Federation
- Language Technology
- Natural Language Processing
- Corpus Linguistics
website: https://www.gu.se/en
---
