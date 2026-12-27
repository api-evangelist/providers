---
access_model:
  confidence: medium
  gated: none
  gated_conflict: 'x-api-posture: private but 11 published API entries'
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Solera Agentic Access
  operation_count: 21
  slug: solera-agentic-access
  summary_line: 21 operations · 5 acting
api_count: 10
apis:
- baseURL: https://api-demo.audatex.com/TestAssignmentapi
  baseurl_source: declared
  description: The Assignment API from Solera — 3 operation(s) for assignment.
  name: Solera Assignment API
  slug: solera-assignment-api
- baseURL: https://api-demo.audatex.com/TestAssignmentapi
  baseurl_source: declared
  description: The EstimateReturn API from Solera — 1 operation(s) for estimatereturn.
  name: Solera Estimate Return API
  slug: solera-estimatereturn-api
- baseURL: https://api-demo.audatex.com/TestAssignmentapi
  baseurl_source: declared
  description: The GetClaimImageResponse API from Solera — 1 operation(s) for getclaimimageresponse.
  name: Solera Get Claim Image Response API
  slug: solera-getclaimimageresponse-api
- baseURL: https://api-demo.audatex.com/TestAssignmentapi
  baseurl_source: declared
  description: The GetDocument API from Solera — 2 operation(s) for getdocument.
  name: Solera Get Document API
  slug: solera-getdocument-api
- baseURL: https://api-demo.audatex.com/TestAssignmentapi
  baseurl_source: declared
  description: The GetDocuments API from Solera — 2 operation(s) for getdocuments.
  name: Solera Get Documents API
  slug: solera-getdocuments-api
- baseURL: https://api-demo.audatex.com/TestAssignmentapi
  baseurl_source: declared
  description: The GetImage API from Solera — 4 operation(s) for getimage.
  name: Solera Get Image API
  slug: solera-getimage-api
- baseURL: https://api-demo.audatex.com/TestAssignmentapi
  baseurl_source: declared
  description: The GetValuation API from Solera — 1 operation(s) for getvaluation.
  name: Solera Get Valuation API
  slug: solera-getvaluation-api
- baseURL: https://api-demo.audatex.com/TestAssignmentapi
  baseurl_source: declared
  description: The GetValuationResponse API from Solera — 1 operation(s) for getvaluationresponse.
  name: Solera Get Valuation Response API
  slug: solera-getvaluationresponse-api
- baseURL: https://api-demo.audatex.com/TestAssignmentapi
  baseurl_source: declared
  description: The GICIntegration API from Solera — 2 operation(s) for gicintegration.
  name: Solera GIC Integration API
  slug: solera-gicintegration-api
- baseURL: https://api-demo.audatex.com/TestAssignmentapi
  baseurl_source: declared
  description: The ValuationReturn API from Solera — 2 operation(s) for valuationreturn.
  name: Solera Valuation Return API
  slug: solera-valuationreturn-api
- baseURL: https://api-demo.audatex.com/TestAssignmentapi
  baseurl_source: declared
  description: The Version API from Solera — 2 operation(s) for version.
  name: Solera Version API
  slug: solera-version-api
artifact_total: 33
asyncapis:
- description: 'Audatex Integrations (EAPI) pushes claim lifecycle events to a CLIENT-hosted HTTPS endpoint. The client registers its callback endpoints and the credentials Audatex should use, per assignment, in the '
  name: Solera / Audatex EAPI Event Callbacks
  slug: solera-eapi-asyncapi
- description: ''
  name: Solera Webhooks
  slug: solera-webhooks
collections:
- collection_type: open
  name: ClaimImages API
  slug: open-solera-claim-images-prod-swagger
- collection_type: open
  name: ClaimImages API
  slug: open-solera-claim-images
- collection_type: open
  name: Solera Dashboard Assignment API
  slug: open-solera-dashboard-assignment
- collection_type: open
  name: EAPI Get Document API
  slug: open-solera-eapi-getdocument
- collection_type: open
  name: Solera Enterprise API
  slug: open-solera-enterprise-assignment-prod-swagger
- collection_type: open
  name: Audatex GetDocuments API
  slug: open-solera-getdocuments-v1
- collection_type: open
  name: Audatex GetDocuments API
  slug: open-solera-getdocuments-v2
- collection_type: open
  name: Audatex Assignment Get Document API
  slug: open-solera-getimage-v1
- collection_type: open
  name: Audatex Assignment Get Document API
  slug: open-solera-getimage-v2
- collection_type: open
  name: EAPI GIC Integration API
  slug: open-solera-gic-integration
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.solera.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/solera/capabilities/solera-capability-edges.yml
  title: Solera Business Capability Map
  type: CapabilityMap
  url: capabilities/solera-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/solera/overlays/solera-dashboard-assignment-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/solera-dashboard-assignment-overlay.yaml
- group: other
  href: https://artifacts.apis.io/solera/overlays/solera-enterprise-assignment-prod-swagger-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/solera-enterprise-assignment-prod-swagger-overlay.yaml
- group: other
  href: https://artifacts.apis.io/solera/overlays/solera-claim-images-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/solera-claim-images-overlay.yaml
- group: other
  href: https://artifacts.apis.io/solera/overlays/solera-claim-images-prod-swagger-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/solera-claim-images-prod-swagger-overlay.yaml
- group: other
  href: https://artifacts.apis.io/solera/overlays/solera-gic-integration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/solera-gic-integration-overlay.yaml
- group: other
  href: https://artifacts.apis.io/solera/overlays/solera-getdocuments-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/solera-getdocuments-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/solera/overlays/solera-getdocuments-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/solera-getdocuments-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/solera/overlays/solera-getimage-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/solera-getimage-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/solera/overlays/solera-getimage-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/solera-getimage-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/solera/overlays/solera-eapi-getdocument-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/solera-eapi-getdocument-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/solera/agentic-access/solera-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/solera-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/solera/security/solera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solera-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/solera/authentication/solera-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solera-authentication.yml
- group: auth
  href: https://artifacts.apis.io/solera/scopes/solera-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/solera-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.solera.com/
- group: other
  title: ''
  type: Company
  url: https://www.solera.com/company/
- group: company
  title: ''
  type: Blog
  url: https://www.solera.com/blog/
- group: start
  title: Solera Integrations Portal
  type: PartnerPortal
  url: https://na.api.solera.com/
- group: auth
  title: Audatex IdentityServer OpenID Configuration
  type: Authentication
  url: https://dispatch-login-demo.audatex.com/.well-known/openid-configuration
- group: other
  title: CIECA
  type: Standards
  url: https://www.cieca.com/
- group: docs
  title: Audatex Swagger UI (production)
  type: APIReference
  url: https://api-prod.audatex.com/TestAssignmentapi/docs/index.html
- group: docs
  title: Estimate Document Return API Integration Guide
  type: Documentation
  url: https://na.api.solera.com/files/Estimate%20Return%20API.pdf
- group: docs
  title: Claim Image Document Return API Integration Guide
  type: Documentation
  url: https://na.api.solera.com/files/ClaimImage%20Return%20API.pdf
- group: docs
  title: GIC Image Capture API Guide
  type: Documentation
  url: https://na.api.solera.com/files/GIC%20-%20Image%20Capture%20API.docx
- group: agent
  href: https://artifacts.apis.io/solera/well-known/solera-well-known.yml
  title: Well-known discovery index
  type: WellKnown
  url: well-known/solera-well-known.yml
- group: other
  href: https://artifacts.apis.io/solera/well-known/solera-openid-configuration.json
  title: Audatex IdentityServer OIDC discovery (production, harvested verbatim)
  type: OpenIDConnect
  url: well-known/solera-openid-configuration.json
- group: design
  href: https://artifacts.apis.io/solera/conformance/solera-conformance.yml
  title: Standards conformance
  type: Conformance
  url: conformance/solera-conformance.yml
- group: design
  href: https://artifacts.apis.io/solera/errors/solera-problem-types.yml
  title: Error catalog
  type: ErrorCatalog
  url: errors/solera-problem-types.yml
- group: design
  href: https://artifacts.apis.io/solera/lifecycle/solera-lifecycle.yml
  title: Versioning, availability, maintenance and onboarding lifecycle
  type: Lifecycle
  url: lifecycle/solera-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/solera/conventions/solera-conventions.yml
  title: Cross-cutting API conventions
  type: Conventions
  url: conventions/solera-conventions.yml
- group: start
  href: https://artifacts.apis.io/solera/sandbox/solera-sandbox.yml
  title: Demo environment and published test identifiers
  type: Sandbox
  url: sandbox/solera-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/solera/changelog/solera-changelog.yml
  title: Integration guide revision history
  type: ChangeLog
  url: changelog/solera-changelog.yml
- group: design
  href: https://artifacts.apis.io/solera/data-model/solera-data-model.yml
  title: Claims data model derived from the specs and data dictionaries
  type: DataModel
  url: data-model/solera-data-model.yml
- group: docs
  href: https://artifacts.apis.io/solera/asyncapi/solera-eapi-asyncapi.yml
  title: Solera / Audatex EAPI event callbacks (AsyncAPI 3.0.0, generated)
  type: AsyncAPI
  url: asyncapi/solera-eapi-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/solera/asyncapi/solera-webhooks.yml
  title: Callback / webhook catalog
  type: Webhooks
  url: asyncapi/solera-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/solera/skills/_index.yml
  title: Agent skills for the Solera / Audatex claims integration
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/solera/mcp/solera-mcp.yml
  title: Candidate MCP tool surface
  type: X-MCPServerCandidate
  url: mcp/solera-mcp.yml
- group: agent
  href: https://artifacts.apis.io/solera/llms/solera-llms.txt
  title: llms.txt for Solera (generated — www.solera.com/llms.txt returns 404)
  type: LLMsTxt
  url: llms/solera-llms.txt
- group: operate
  title: Contact Solera
  type: Support
  url: https://www.solera.com/contact-us/
- group: operate
  title: MySupportGarage self-service support
  type: HelpCenter
  url: https://www.mysupportgarage.com
- group: start
  title: Getting Started (Estimate Document Return API Integration Guide, section 3)
  type: GettingStarted
  url: https://na.api.solera.com/files/Estimate%20Return%20API.pdf
- group: commercial
  title: US and Canada Master Services Agreement
  type: TermsOfService
  url: https://www.solera.com/us-canada-master-services-agreement/
- group: commercial
  title: Service Provider Specific Terms
  type: TermsOfService
  url: https://www.solera.com/product-specific-terms/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.solera.com/privacy-policy/
- group: commercial
  title: Privacy Center
  type: Privacy
  url: https://www.solera.com/privacy-center/
- group: commercial
  title: Legal
  type: Legal
  url: https://www.solera.com/legal/
- group: other
  title: Policies and Downloads
  type: Policies
  url: https://www.solera.com/policies-downloads/
- group: company
  title: News
  type: News
  url: https://www.solera.com/news/
- group: other
  title: Solutions
  type: Solutions
  url: https://www.solera.com/solutions/
- group: company
  title: Careers
  type: Careers
  url: https://www.solera.com/careers/
created: '2026-07-25'
description: Solera is a Westlake, Texas headquartered vehicle lifecycle management software, data, and services company operating in more than 100 countries, and one of the claims-technology intermediaries that sits between property and casualty insurers and the repair, salvage, and fleet economy rather than underwriting risk itself. Its insurance-facing business is automobile physical damage claims — first notice of loss intake, photo and AI damage assessment, repair cost estimating, total loss valuation, parts sourcing, and claims workflow — delivered through the Audatex and Qapter brands alongside Vehicle Repair (Identifix, Autodata, Hollander), Dealer Solutions (DealerSocket, cap hpi), and Fleet Solutions (Omnitracs, SmartDrive, eDriving) divisions. Its API posture is characteristic of the United States insurance market seam — there is no self-serve developer portal on solera.com, no signup, and no public API key. The Solera Integrations portal at na.api.solera.com returns HTTP 200
  to an Audatex user ID and password login wall, and onboarding is a provisioned B2B integration run through a Solera account representative with a kickoff meeting and UAT. What is genuinely public is a set of anonymously readable Swagger UI reference pages and machine readable OpenAPI 3.0.1 documents on the Audatex demo API host, plus PDF integration guides on na.api.solera.com/files, covering assignment dispatch and first notice of loss, claim image retrieval, and GIC integration. Authentication is OAuth 2.0 against an IdentityServer discovery document at dispatch-login-demo.audatex.com with resource scopes including b2b.fnol.api, gofnol.api, estimatics.api, and hqclaims.api. Solera does not reference ACORD anywhere in its public integration documentation. Its published standards alignment is CIECA instead — Audatex is documented as a Corporate Technology member of the Collision Industry Electronic Commerce Association and licensed to use CIECA standards, with the BMS 5.7 schema as the
  data mapping baseline for estimate return, which is the auto physical damage sector's analogue to ACORD rather than ACORD itself.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Solera
nav: Providers
network: true
overview: 'Solera publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Assignment API, Estimate Return API, Get Claim Image Response API, and 8 more. Tagged areas include Insurance, United States, Property and Casualty, Claims, and Claims Technology.


  The Solera catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Solera''s developer surface includes authentication, engineering blog, API reference, documentation, sandbox, changelog, support, and 45 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Solera API Rules
  rule_count: 51
  severity_counts:
    error: 40
    hint: 0
    info: 5
    warn: 6
  slug: solera-rules
scopes:
- name: Solera Scopes
  scope_count: 4
  slug: solera-scopes
  summary_line: 4 scopes · password
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.51
      facet: regulatory
      mean: 16.6
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.42
  coverage:
    artifact_dirs: 30
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 45.0
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/solera/solera-2026-08-17T081956.png
security:
- kind: authentication
  name: Solera Authentication
  slug: solera-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Solera Domain Security
  slug: solera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Authenticate against the Audatex IdentityServer
  slug: solera-authenticate
  url: https://artifacts.apis.io/solera/skills/solera-authenticate.md
- name: Dispatch an assignment to Audatex
  slug: solera-dispatch-assignment
  url: https://artifacts.apis.io/solera/skills/solera-dispatch-assignment.md
- name: Run the GIC image-capture integration
  slug: solera-gic-image-capture
  url: https://artifacts.apis.io/solera/skills/solera-gic-image-capture.md
- name: Retrieve claim images
  slug: solera-retrieve-claim-images
  url: https://artifacts.apis.io/solera/skills/solera-retrieve-claim-images.md
- name: Retrieve estimate documents after an estimate completes
  slug: solera-retrieve-estimate-documents
  url: https://artifacts.apis.io/solera/skills/solera-retrieve-estimate-documents.md
slug: solera
tags:
- Insurance
- United States
- Property and Casualty
- Claims
- Claims Technology
- Automotive Claims
- FNOL
- Vehicle Damage Assessment
- Risk Data
- CIECA
- Insurtech
website: https://www.solera.com/
---
