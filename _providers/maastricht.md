---
access_model:
  confidence: high
  label: Free and keyless where public; institutional affiliation where not
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
  trial: false
  try_now: true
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Maastricht University Agentic Access
  operation_count: 1
  slug: maastricht-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: 'Maastricht University runs its own identity provider on login.maastrichtuniversity.nl and publishes two machine-readable discovery documents without authentication: an OpenID Connect configuration (is'
  name: Maastricht University Identity Provider (ADFS / SURFconext / eduGAIN)
  slug: identity-federation
- description: Self-hosted GitLab instance on the university's own domain, serving UM research and teaching projects. Its REST API v4 answers unauthenticated public-project queries — GET /api/v4/projects returned 20
  name: Maastricht University GitLab
  slug: gitlab
- description: The Institute of Data Science maintains an active public GitHub organization (220 public repositories) with institution-authored open-source data-science tooling — RDF knowledge-graph builders, rdflib
  name: Maastricht University Institute of Data Science (Open Source)
  slug: ids-github
- description: DataHub is Maastricht University's own research data management service, built and maintained by UM Research IT on an iRODS foundation. Its GitHub organization holds 38 institution-authored repositori
  name: DataHub Maastricht (Research IT) Open Source
  provenance: unpublished
  slug: datahub-github
- description: The University Library publishes 46 public repositories of research-data-management support material, open training content and open-source software, including DataverseNL analysis tooling and an Omek
  name: Maastricht University Library Open Source
  slug: library-github
- description: Maastricht University's published research data lives in a collection (alias "maastricht") inside DataverseNL, the shared national Dataverse installation. There is no maastricht.dataverse.nl — the rel
  name: Maastricht University research data collection on DataverseNL
  slug: dataversenl
- description: The Elsevier Pure web service on the university's CRIS host. Its documentation page canonicalises to https://api.elsevierpure.com/ws/api/documentation/index.html and /ws/api/524/openapi.yaml returns 4
  name: Maastricht University Research Portal (Pure) REST API
  slug: pure-ws-api
- description: Instructure Canvas tenant on the university's own hostname. GET /api/v1/accounts returned 401 on 2026-08-30, confirming a live Canvas REST API gated behind institutional credentials. Canvas implies LT
  name: Maastricht University Canvas LMS
  slug: canvas
- description: 'Library discovery runs on OCLC''s hosted WorldCat Discovery under an institution-specific subdomain. A textbook tenant: Maastricht''s holdings, OCLC''s platform and OCLC''s API contract. No institution-op'
  name: Maastricht University Library discovery (OCLC WorldCat)
  slug: worldcat-discovery
- baseURL: https://cris.maastrichtuniversity.nl/ws/oai
  baseurl_source: declared
  description: OAI-PMH 2.0 verbs. Every response is an application/xml OAI-PMH envelope.
  name: Maastricht University Harvesting API
  slug: maastricht-harvesting-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/maastricht/agentic-access/maastricht-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/maastricht-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/maastricht/rules/maastricht-rules.yml
  title: ''
  type: Spectral
  url: rules/maastricht-rules.yml
- group: design
  href: https://artifacts.apis.io/maastricht/json-ld/maastricht-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/maastricht-context.jsonld
- group: design
  href: https://artifacts.apis.io/maastricht/data-model/maastricht-data-model.yml
  title: ''
  type: DataModel
  url: data-model/maastricht-data-model.yml
- group: auth
  href: https://artifacts.apis.io/maastricht/security/maastricht-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/maastricht-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/maastricht/well-known/maastricht-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/maastricht-security.txt
- group: auth
  href: https://artifacts.apis.io/maastricht/well-known/maastricht-library-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/maastricht-library-security.txt
- group: auth
  href: https://artifacts.apis.io/maastricht/well-known/maastricht-gitlab-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/maastricht-gitlab-security.txt
- group: agent
  href: https://artifacts.apis.io/maastricht/well-known/maastricht-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maastricht-well-known.yml
- group: other
  href: https://artifacts.apis.io/maastricht/hosts/maastricht-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maastricht-hosts.yml
- group: other
  href: https://artifacts.apis.io/maastricht/vendors/maastricht-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maastricht-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.maastrichtuniversity.nl/studeren/studentenleven/coming-netherlands-abroad/registering-your-first-address-netherlands
- group: company
  title: ''
  type: BlogRSS
  url: https://www.maastrichtuniversity.nl/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.maastrichtuniversity.nl/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MaastrichtUniversity
- group: build
  title: ''
  type: GitHub
  url: https://github.com/MaastrichtU-IDS
- group: build
  title: ''
  type: SourceCode
  url: https://gitlab.maastrichtuniversity.nl/explore/projects
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/maastricht-university/
- group: other
  title: ''
  type: IdentityFederation
  url: https://login.maastrichtuniversity.nl/FederationMetadata/2007-06/FederationMetadata.xml
- group: auth
  title: ''
  type: Authentication
  url: https://login.maastrichtuniversity.nl/adfs/.well-known/openid-configuration
- group: other
  title: ''
  type: ResearchRepository
  url: https://dataverse.nl/dataverse/maastricht
- group: build
  title: ''
  type: LibraryCatalog
  url: https://maastrichtuniversity.on.worldcat.org/discovery
- group: other
  title: ''
  type: ResearchComputing
  url: https://dsri.maastrichtuniversity.nl/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.maastrichtuniversity.nl/news/policy-framework-generative-ai-officially-published
- group: build
  title: ''
  type: AITooling
  url: https://www.maastrichtuniversity.nl/education/edlab/ai-education-maastricht-university
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.maastrichtuniversity.nl/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.maastrichtuniversity.nl/disclaimer
- group: operate
  title: ''
  type: Support
  url: https://www.maastrichtuniversity.nl/contact
- group: company
  title: ''
  type: Blog
  url: https://www.maastrichtuniversity.nl/news
- group: other
  title: ''
  type: Research
  url: https://www.maastrichtuniversity.nl/research
- group: design
  href: https://artifacts.apis.io/maastricht/conformance/maastricht-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maastricht-conformance.yml
- group: auth
  href: https://artifacts.apis.io/maastricht/authentication/maastricht-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maastricht-authentication.yml
- group: auth
  href: https://artifacts.apis.io/maastricht/scopes/maastricht-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/maastricht-scopes.yml
- group: design
  href: https://artifacts.apis.io/maastricht/errors/maastricht-errors.yml
  title: ''
  type: Errors
  url: errors/maastricht-errors.yml
- group: design
  href: https://artifacts.apis.io/maastricht/vocabulary/maastricht-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/maastricht-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/maastricht/lifecycle/maastricht-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/maastricht-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/maastricht/capabilities/maastricht-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/maastricht-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/maastricht/security/maastricht-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/maastricht-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/maastricht/security/maastricht-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maastricht-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/maastricht/plans/maastricht-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maastricht-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/maastricht/rate-limits/maastricht-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maastricht-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/maastricht/finops/maastricht-finops.yml
  title: ''
  type: FinOps
  url: finops/maastricht-finops.yml
- group: other
  href: https://artifacts.apis.io/maastricht/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/maastricht/terms/maastricht-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/maastricht-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/maastricht/privacy/maastricht-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/maastricht-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/maastricht/ai-preferences/maastricht-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/maastricht-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/maastricht/data-license/maastricht-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/maastricht-data-license.yml
coverage:
  checked: '2026-12-12'
  detail: GitLab API endpoint returns HTML SPA without downloadable spec.
  evidence:
  - status: 200
    url: https://gitlab.maastrichtuniversity.nl/api/v4/projects
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-03'
description: 'Maastricht University (UM) is a public research university in Maastricht, Netherlands, founded in 1976 and known internationally for its Problem-Based Learning model. Measured honestly, UM operates no API programme: there is no developer portal, no api.maastrichtuniversity.nl, no status page, no published versioning or deprecation policy, and no first-party OpenAPI anywhere on its estate. What it does operate is a small set of standards-based surfaces on its own domain — a live, keyless OAI-PMH 2.0 harvesting endpoint at cris.maastrichtuniversity.nl serving 798,420 records across six metadata profiles including OpenAIRE CERIF 1.2 with resolvable ORCID iDs; a self-hosted GitLab whose REST API answers unauthenticated project queries; and its own ADFS identity provider publishing both OpenID Connect discovery and signed SAML 2.0 federation metadata, with its entity carried in SURFconext and thereby eduGAIN. Everything else that looks like a Maastricht API is a purchase: research
  data lives in a collection inside the shared national DataverseNL installation, the CRIS is Elsevier Pure, the LMS is Instructure Canvas, and library discovery is OCLC WorldCat. Those are recorded here as tenant relationships, not as Maastricht''s engineering.'
examples:
- key_count: 26
  name: Maastricht University Adfs Openid Configuration Example
  slug: maastricht-adfs-openid-configuration-example
finops:
- has_sources: true
  method: generated
  name: Maastricht University Finops
  primary_unit: ''
  service_category: Education
  slug: maastricht-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maastricht.png
json_schemas:
- name: OAIPMHResponse
  property_count: 3
  slug: maastricht-oaipmhresponse
jsonld:
- class_count: 2
  name: Maastricht Context
  property_count: 5
  slug: maastricht-context
layout: provider
modified: '2026-10-06'
name: Maastricht University
nav: Providers
network: true
overview: 'Maastricht University publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Harvesting API. Tagged areas include University, Higher Education, Education, Netherlands, and Europe.


  The Maastricht University catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Maastricht University''s developer surface includes signup flow, GitHub presence, authentication, support, engineering blog, and 42 more developer resources.'
plans:
- name: Maastricht University Plans Pricing
  plan_count: 2
  slug: maastricht-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Maastricht University Rate Limits
  slug: maastricht-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Maastricht University API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: maastricht-rules
scopes:
- name: Maastricht University Scopes
  scope_count: 10
  slug: maastricht-scopes
  summary_line: 10 scopes
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.35
      facet: regulatory
      mean: 18.4
      score: 40.7
      weight: 0.15
    base: 35.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.61
  coverage:
    artifact_dirs: 38
    catalog_earned: 55.4
    catalog_earned_first_party: 0.0
    catalog_gap: 59.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 44.7
    contract_governance: 45.5
    contract_quality: 24.1
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 40.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/maastricht/maastricht-2026-06-20T184821.png
security:
- kind: authentication
  name: Maastricht University Authentication
  slug: maastricht-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Maastricht University Domain Security
  slug: maastricht-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Maastricht University Vulnerability Disclosure
  slug: maastricht-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: maastricht
tags:
- University
- Higher Education
- Education
- Netherlands
- Europe
- Research Data
- Research Repository
- Identity Federation
- OAI-PMH
- Open Access
- Public Research University
website: https://www.maastrichtuniversity.nl/
---
