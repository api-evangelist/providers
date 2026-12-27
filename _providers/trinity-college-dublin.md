---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 12
apis:
- description: 'Trinity''s own Shibboleth IdP, self-hosted on its own registrable domain: idp.tcd.ie resolves through idpha.tcd.ie to 134.226.14.232, inside Trinity''s 134.226.0.0/16 allocation. The metadata endpoint s'
  name: Trinity Shibboleth Identity Provider (SAML 2.0 metadata)
  slug: shibboleth-idp
- description: Trinity's Microsoft Entra ID tenant, d595be8d-b306-45f4-8064-9e5b82fbe52b, resolved from the tcd.ie domain hint. OpenID Connect discovery and SAML federation metadata both answer unauthenticated. Reco
  name: Trinity Microsoft Entra ID tenant (OIDC + SAML metadata)
  slug: entra-id-tenant
- description: TARA is Trinity's open-access institutional repository, a DSpace deployment on Trinity's own host (www.tara.tcd.ie) with its own DataCite repository registration, TCD.TARA. It exposes an OAI-PMH inter
  name: TARA OAI-PMH (Trinity's Access to Research Archive)
  slug: tara-oai
- description: The Library of Trinity College Dublin's Hyrax/Samvera digital asset repository, on Trinity's own host and built from Trinity's own open-source application (github.com/TCDLibrary/TCD-Hyrax-Web-App), se
  name: TCD Digital Collections (IIIF Presentation)
  slug: digital-collections-iiif
- description: Ireland's national legal-deposit digital repository, administered by the Library of Trinity College Dublin (OAI-PMH Identify reports adminEmail edepositadmin@tcd.ie) and registered under Trinity's Dat
  name: eDeposit Ireland — OAI-PMH and DSpace REST
  slug: edeposit-ireland
- description: An OpenSearch 1.1 description document served as application/xml from Trinity's own domain and explicitly authored by Trinity — the document's own Developer element reads "Trinity College Dublin, Digi
  name: Trinity College Dublin site OpenSearch description
  slug: opensearch
- description: Trinity is a DataCite consortium organization, symbol TCD, country IE, linked to https://ror.org/02tyrky19. It holds five prefixes (10.25546, 10.48495, 10.57864, 10.60557, 10.82163) and five registere
  name: DataCite consortium membership (provider TCD)
  slug: datacite-registrant
- description: Crossref member 49418, "Trinity College Dublin, the University of Dublin", holding prefix 10.69731. As of the 2026-09-01 probe the member record reports zero deposited DOIs — a live membership that is
  name: Crossref membership (member 49418)
  slug: crossref-member
- description: Trinity's Research Organization Registry identifier, https://ror.org/02tyrky19, the canonical machine-readable organizational identity used across DataCite, Crossref and OpenAIRE. The DataCite provide
  name: ROR organization record (02tyrky19)
  slug: ror-record
- description: Trinity Library's LibCal tenancy on Springshare's platform, tcd-ie.libcal.com. The public widget endpoint api_hours_today.php returns a machine-parseable per-branch hours fragment unauthenticated; the
  name: Library opening hours and room booking (Springshare LibCal)
  slug: libcal
- description: 'Trinity Library''s LibGuides tenancy at libguides.tcd.ie, the published documentation surface for TARA and for the Library''s generative-AI referencing guidance. The LibGuides API path returns 404 — no '
  name: Library subject and research guides (Springshare LibGuides)
  provenance: unpublished
  slug: libguides
- description: Trinity's own research information system at rss.tcd.ie, resolving through tcdlocalportalha.tcd.ie to 134.226.14.238 inside Trinity's own network. Sign-in redirects to Trinity's Entra ID tenant via SA
  name: Trinity Research Support System (RSS)
  slug: research-support-system
artifact_total: 18
common:
- group: company
  title: ''
  type: Website
  url: https://www.tcd.ie/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tcd.ie/library/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TCDLibrary
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/TCDLibrary/TCD-Hyrax-Web-App
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/TCDLibrary/TCD-Hyrax-Web-App/issues
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/trinity-college-dublin/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tcd.ie/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tcd.ie/disclaim/
- group: operate
  title: ''
  type: Support
  url: https://www.tcd.ie/itservices/our-services/it-service-desk/
- group: other
  title: ''
  type: IdentityFederation
  url: https://www.tcd.ie/itservices/our-services/edugate---federated-access/
- group: other
  title: ''
  type: ResearchRepository
  url: https://www.tcd.ie/library/riss/tara/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://www.tcd.ie/library/opub/catalogues.php
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.tcd.ie/courses/
- group: other
  title: ''
  type: ResearchComputing
  url: https://www.tchpc.tcd.ie/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.tcd.ie/academic-affairs/what-we-do/whats-new/generative-ai-statement/
- group: build
  title: ''
  type: AITooling
  url: https://www.tcd.ie/itservices/keeping-it-secure/artificial-intelligence-ai/
- group: auth
  href: https://artifacts.apis.io/trinity-college-dublin/authentication/trinity-college-dublin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trinity-college-dublin-authentication.yml
- group: design
  href: https://artifacts.apis.io/trinity-college-dublin/conformance/trinity-college-dublin-domain-standards.yml
  title: ''
  type: Conformance
  url: conformance/trinity-college-dublin-domain-standards.yml
- group: auth
  href: https://artifacts.apis.io/trinity-college-dublin/security/trinity-college-dublin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trinity-college-dublin-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/trinity-college-dublin/plans/trinity-college-dublin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trinity-college-dublin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trinity-college-dublin/rate-limits/trinity-college-dublin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trinity-college-dublin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trinity-college-dublin/finops/trinity-college-dublin-finops.yml
  title: ''
  type: FinOps
  url: finops/trinity-college-dublin-finops.yml
- group: other
  href: https://artifacts.apis.io/trinity-college-dublin/review.yml
  title: ''
  type: Review
  url: review.yml
- group: design
  href: https://artifacts.apis.io/trinity-college-dublin/json-ld/trinity-college-dublin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trinity-college-dublin-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/trinity-college-dublin/terms/trinity-college-dublin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trinity-college-dublin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trinity-college-dublin/privacy/trinity-college-dublin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trinity-college-dublin-privacy-policy.yml
created: '2026-06-03'
description: 'Trinity College Dublin, the University of Dublin, founded in 1592, is Ireland''s oldest university and a legal deposit library for Ireland and the United Kingdom since 1801. Trinity operates no public developer portal, publishes no OpenAPI, issues no API keys and runs no documented open-API programme — and this profile says so rather than padding the gap. What Trinity does operate, and what is recorded here, is standards-based scholarly and identity infrastructure: a self-hosted Shibboleth Identity Provider on its own domain (idp.tcd.ie, scope tcd.ie) registered in HEAnet''s Edugate federation and exported to eduGAIN; a Microsoft Entra ID tenant with live OIDC discovery; an OpenSearch 1.1 description document authored by Trinity''s own Digital and Web team; DataCite consortium membership with five prefixes and 16,031 DOIs across five registered repositories; and Crossref membership. Its two flagship repositories — TARA (DSpace) and Digital Collections (Hyrax/Samvera, home of
  the Book of Kells) — sit on Trinity''s own hosts but are fronted by Cloudflare and F5 bot-mitigation that returns a challenge to every unattended client, so they are live but not machine-callable. eDeposit Ireland, the national legal-deposit repository Trinity Library administers, is the one repository that answers a harvester, and it does so as a tenant on Atmire''s Open Repository platform rather than as Trinity''s own engineering.'
finops:
- has_sources: true
  method: generated
  name: Trinity College Dublin Finops
  primary_unit: ''
  service_category: Education
  slug: trinity-college-dublin-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trinity-college-dublin.png
jsonld:
- class_count: 20
  name: Trinity College Dublin Context
  property_count: 2
  slug: trinity-college-dublin-context
layout: provider
modified: '2026-09-01'
name: Trinity College Dublin
nav: Providers
network: true
overview: 'Trinity College Dublin is listed with 11 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include University, Higher Education, Education, Ireland, and Research Repository.


  The Trinity College Dublin catalog on APIs.io includes 1 JSON-LD context.


  Trinity College Dublin''s developer surface includes documentation, support, authentication, and 23 more developer resources.'
plans:
- name: Trinity College Dublin Plans Pricing
  plan_count: 2
  slug: trinity-college-dublin-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Trinity College Dublin Rate Limits
  slug: trinity-college-dublin-rate-limits
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 18.4
      score: 18.7
      weight: 0.15
    base: 23.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.7
  coverage:
    artifact_dirs: 14
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 16.8
    developer_ergonomics: 25.6
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ireland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 23.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trinity-college-dublin/trinity-college-dublin-2026-06-20T195720.png
security:
- kind: authentication
  name: Trinity College Dublin Authentication
  slug: trinity-college-dublin-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Trinity College Dublin Domain Security
  slug: trinity-college-dublin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trinity-college-dublin
tags:
- University
- Higher Education
- Education
- Ireland
- Research Repository
- Identity Federation
- Library
- Open Access
- Digital Collections
- IIIF
- OAI-PMH
- Shibboleth
- DataCite
- Legal Deposit
website: https://www.tcd.ie/
---
