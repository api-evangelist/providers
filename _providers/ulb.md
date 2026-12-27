---
access_model:
  confidence: high
  label: Free · no credential required
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: OpenSearch 1.1 description document for the DI-fusion discovery interface, allowing a client to register DI-fusion as a search provider and construct query URLs programmatically. HTTP 200, text/xml, 7
  name: DI-fusion OpenSearch Description
  slug: difusion-opensearch
- description: ULB's institutional SAML 2.0 identity provider publishes complete, unauthenticated metadata at https://auth.ulb.be/idp/metadata — IDPSSODescriptor and AttributeAuthorityDescriptor roles, SingleSignOnS
  name: ULB Shibboleth Identity Provider (SAML 2.0 metadata)
  slug: shibboleth-idp
- baseURL: https://difusion-svc.ulb.ac.be
  baseurl_source: declared
  description: Publication lists for a group of ULB scholars.
  name: Université libre de Bruxelles Group API
  slug: ulb-group-api
- baseURL: https://difusion.ulb.ac.be/vufind
  baseurl_source: contract
  description: The six OAI-PMH 2.0 protocol verbs.
  name: Université libre de Bruxelles OAI PMH API
  slug: ulb-oai-pmh-api
- baseURL: https://difusion-svc.ulb.ac.be
  baseurl_source: declared
  description: Publication lists for one identified ULB scholar.
  name: Université libre de Bruxelles Scholar API
  slug: ulb-scholar-api
artifact_total: 13
common:
- group: company
  title: ''
  type: Website
  url: https://www.ulb.be/en
- group: start
  title: ''
  type: Portal
  url: https://difusion.ulb.ac.be/
- group: other
  title: ''
  type: ResearchRepository
  url: https://bib.ulb.be/en/find-documents/di-fusion
- group: docs
  title: ''
  type: Documentation
  url: https://bib.ulb.be/medias/fichier/difusion-download-and-api_1678451163130-pdf?ID_FICHE=10054&INLINE=FALSE
- group: other
  title: ''
  type: IdentityFederation
  url: https://auth.ulb.be/idp/metadata
- group: build
  title: ''
  type: LibraryCatalog
  url: https://bib.ulb.be/en
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.ulb.be/fr/se-former/catalogue-des-formations
- group: other
  title: ''
  type: AIPolicy
  url: https://www.ulb.be/fr/intelligence-artificielle/note-dintention-relative-aux-outils-dia-dans-lenseignement-a-lulb
- group: build
  title: ''
  type: AITooling
  url: https://www.ulb.be/fr/intelligence-artificielle/academ-ia
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ulb
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bib.ulb.be/en/find-documents/di-fusion/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ulb.be/fr/mentions-legales/politique-de-protection-des-donnees-a-lulb
- group: operate
  title: ''
  type: Support
  url: https://www.ulb.be/en/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.ulb.be/fr/actus-et-agenda
- group: company
  title: ''
  type: LinkedIn
  url: https://be.linkedin.com/school/universite-libre-de-bruxelles/
- group: auth
  href: https://artifacts.apis.io/ulb/security/ulb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ulb-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ulb/plans/ulb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ulb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ulb/rate-limits/ulb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ulb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ulb/finops/ulb-finops.yml
  title: ''
  type: FinOps
  url: finops/ulb-finops.yml
- group: other
  href: https://artifacts.apis.io/ulb/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/ulb/terms/ulb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ulb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ulb/privacy/ulb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ulb-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ulb/eligibility/ulb-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ulb-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ulb/data-license/ulb-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ulb-data-license.yml
created: '2026-06-03'
description: 'Université libre de Bruxelles (ULB) is a French-speaking research university in Brussels, Belgium, founded in 1834 and funded through the Fédération Wallonie-Bruxelles. Unusually for this cohort, ULB operates its research infrastructure itself rather than renting it: there is no Figshare, Elsevier Pure, Dataverse or Ex Libris Esploro tenant under ULB''s name, and the one documented API it publishes is its own engineering. DI-fusion, the institutional repository run by the ULB Libraries, exposes a bespoke HTTP export service at difusion-svc.ulb.ac.be that renders a scholar''s or a group''s publication list in APA, BibTeX, RIS, CSV and three ULB XML formats, documented in a 15-page PDF the library publishes itself. ULB also runs a Shibboleth SAML 2.0 identity provider registered in the Belnet R&E Federation and visible in eduGAIN, an OAI-PMH endpoint and an OpenSearch description on its self-hosted VuFind discovery layer, and mints its own info:ulb-repo/semantics/ publication-type
  vocabulary. The footprint is small and visibly under-maintained: the richest documented export format returns 403, the format added by the most recent documentation revision returns 500, the OAI-PMH endpoint answers Identify but rejects the metadata prefix it advertises so nothing can actually be harvested, the advertised unAPI server does not answer, and the DSpace instance behind its full-text links is erroring. There is no developer portal, no changelog, no status page, no OpenAPI of ULB''s own, and every other ULB system — timetable, registrar, library discovery, researcher CVs — is behind the central ULB login or unreachable from the public internet.'
finops:
- has_sources: true
  method: generated
  name: Université libre de Bruxelles Finops
  primary_unit: ''
  service_category: Education
  slug: ulb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ulb.png
json_schemas:
- name: DI-fusion publication list (xml-brief)
  property_count: 2
  slug: ulb-difusion-publist
jsonld:
- class_count: 11
  name: Ulb Context
  property_count: 5
  slug: ulb-context
layout: provider
modified: '2026-08-30'
name: Université libre de Bruxelles
nav: Providers
network: true
overview: 'Université libre de Bruxelles publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Group API, OAI PMH API, Scholar API, and 2 more. Tagged areas include University, Higher Education, Education, Belgium, and Europe.


  The Université libre de Bruxelles catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Université libre de Bruxelles'' developer surface includes developer portal, documentation, support, engineering blog, and 20 more developer resources.'
plans:
- name: Université libre de Bruxelles Plans Pricing
  plan_count: 2
  slug: ulb-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: Université libre de Bruxelles Rate Limits
  slug: ulb-rate-limits
rules:
- authorship: derived
  effective_rule_count: 0
  extends: []
  name: Université libre de Bruxelles — difusion rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: ulb-difusion-rules
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 18.4
      score: 20.9
      weight: 0.15
    base: 31.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.03
  coverage:
    artifact_dirs: 25
    catalog_earned: 59.4
    catalog_earned_first_party: 5.0
    catalog_gap: 55.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 15.2
    contract_quality: 31.0
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ulb/ulb-2026-06-20T200008.png
security:
- kind: authentication
  name: Université libre de Bruxelles Authentication
  slug: ulb-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Université libre de Bruxelles Domain Security
  slug: ulb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ulb
tags:
- University
- Higher Education
- Education
- Belgium
- Europe
- Research
- Research Data
- Institutional Repository
- Open Access
- Identity Federation
- OAI-PMH
- Library
website: https://www.ulb.be/en
---
