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
api_count: 9
apis:
- description: CWRU's own Shibboleth Identity Provider, entityID urn:mace:incommon:case.edu. Every SingleSignOnService binding in the production descriptor is on CWRU's own registrable domain — https://login.case.ed
  name: CWRU Shibboleth Identity Provider (SAML 2.0 metadata)
  slug: shibboleth-idp
- description: CWRU runs an Apereo CAS deployment at login.case.edu as its campus single sign-on service. The CAS 3.0 protocol validation endpoint /cas/p3/serviceValidate answers unauthenticated with a well-formed c
  name: CWRU Apereo CAS single sign-on (login.case.edu)
  slug: apereo-cas
- description: An open OAI-PMH 2.0 metadata provider on CWRU's own host. Identify reports repositoryName "Scholarly Commons @ Case Western Reserve University", repositoryIdentifier commons.case.edu, earliestDatestam
  name: Scholarly Commons @ CWRU — OAI-PMH 2.0 provider
  slug: scholarly-commons-oai-pmh
- description: CWRU's Microsoft Entra ID tenant, dc1c97ee-7a12-4624-9a01-9ad4f05d1311, resolved from the case.edu domain hint. OpenID Connect discovery answers unauthenticated at https://login.microsoftonline.com/ca
  name: CWRU Microsoft Entra ID tenant (OIDC + SAML metadata)
  slug: entra-id-tenant
- description: CWRU is a registered Crossref member, id 7530, primary-name "Case Western Reserve University", holding six DOI prefixes (10.18062, 10.18581, 10.18582, 10.18695, 10.28953, 10.20411) and 475 deposited D
  name: Crossref member registration — Case Western Reserve University (member 7530)
  slug: crossref-member
- description: CWRU's Research Organization Registry record, https://ror.org/051fd9666, established 1826, domain case.edu, located in Cleveland, Ohio, US. External identifiers cross-walk to Crossref Funder IDs 10000
  name: ROR organization record — Case Western Reserve University (051fd9666)
  slug: ror-record
- description: CWRU's institutional analytics platform, hosted on its own domain at data.case.edu. The unauthenticated Tableau REST serverInfo endpoint reports productVersion 2025.1.5 (build 20251.25.0724.1105), pre
  name: CWRU Tableau Server deployment (data.case.edu)
  slug: tableau-server
- description: CWRU's library discovery layer is an Ex Libris Primo view operated through the OhioLINK consortium. digital.case.edu — a CWRU-owned hostname — redirects to ohiolink-cwru.primo.exlibrisgroup.com with t
  name: CWRU library discovery — Ex Libris Primo view 01OHIOLINK_CWRU:CWRUC
  slug: primo-discovery-view
- description: The 2026-27 General Bulletin, CWRU's authoritative course catalog, runs on Leepfrog CourseLeaf at bulletin.case.edu — a CWRU host, a vendor product. It publishes a sitemap (https://bulletin.case.edu/s
  name: CWRU General Bulletin — Leepfrog CourseLeaf catalog (bulletin.case.edu)
  slug: courseleaf-bulletin
artifact_total: 15
common:
- group: company
  title: ''
  type: Website
  url: https://case.edu/
- group: docs
  title: ''
  type: Documentation
  url: https://case.edu/utech/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cwru
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/case-western-reserve-university/
- group: company
  title: ''
  type: Blog
  url: https://case.edu/news/
- group: operate
  title: ''
  type: Support
  url: https://cwru.teamdynamix.com/TDClient/126/Portal/Home/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://case.edu/utech/policies/legal-privacy-notice/
- group: auth
  title: ''
  type: Authentication
  url: https://login.case.edu/
- group: other
  title: ''
  type: IdentityFederation
  url: https://mdq.incommon.org/entities/urn%3Amace%3Aincommon%3Acase.edu
- group: other
  title: ''
  type: ResearchRepository
  url: https://commons.case.edu/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://ohiolink-cwru.primo.exlibrisgroup.com/discovery/search?vid=01OHIOLINK_CWRU:CWRUC
- group: learn
  title: ''
  type: CourseCatalog
  url: https://bulletin.case.edu/
- group: other
  title: ''
  type: OpenData
  url: https://case.edu/registrar/general/statistics-and-data
- group: other
  title: ''
  type: ResearchComputing
  url: https://case.edu/utech/departments/research-computing-and-infrastructure-services
- group: other
  title: ''
  type: AIPolicy
  url: https://case.edu/ai/governance-policies
- group: build
  title: ''
  type: AITooling
  url: https://case.edu/ai/tools-resources
- group: design
  href: https://artifacts.apis.io/case-western-reserve-university/conformance/case-western-reserve-university-domain-standards.yml
  title: ''
  type: Conformance
  url: conformance/case-western-reserve-university-domain-standards.yml
- group: auth
  href: https://artifacts.apis.io/case-western-reserve-university/security/case-western-reserve-university-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/case-western-reserve-university-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/case-western-reserve-university/plans/case-western-reserve-university-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/case-western-reserve-university-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/case-western-reserve-university/rate-limits/case-western-reserve-university-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/case-western-reserve-university-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/case-western-reserve-university/finops/case-western-reserve-university-finops.yml
  title: ''
  type: FinOps
  url: finops/case-western-reserve-university-finops.yml
- group: other
  href: https://artifacts.apis.io/case-western-reserve-university/review.yml
  title: ''
  type: Review
  url: review.yml
- group: design
  href: https://artifacts.apis.io/case-western-reserve-university/json-ld/case-western-reserve-university-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/case-western-reserve-university-context.jsonld
- group: other
  title: ''
  type: ProductPage
  url: https://researchguides.case.edu/discovery
- group: other
  href: https://artifacts.apis.io/case-western-reserve-university/privacy/case-western-reserve-university-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/case-western-reserve-university-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/case-western-reserve-university/ai-preferences/case-western-reserve-university-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/case-western-reserve-university-ai-preferences.yml
created: '2026-06-03'
description: 'Case Western Reserve University (CWRU) is a private research university in Cleveland, Ohio, founded 1826 and a member of the Association of American Universities. It operates no public developer portal and no public API program: api.case.edu, developer.case.edu and developers.case.edu do not resolve, case.edu/llms.txt and /.well-known/security.txt both return 404, and its GitHub organization (github.com/cwru) holds six repositories of which four are archived web-template tooling last touched in 2016-17. What CWRU does operate, and what this profile records, is a small set of genuinely institution-run identity and harvesting surfaces — a Shibboleth SAML 2.0 Identity Provider on login.case.edu registered in InCommon (urn:mace:incommon:case.edu, scoped to case.edu and eight school subdomains), an Apereo CAS single sign-on service on the same host, and an open OAI-PMH 2.0 provider for Scholarly Commons at commons.case.edu — alongside tenancies it holds on other people''s platforms
  (bepress Digital Commons, Ex Libris Primo through the OhioLINK consortium, Tableau Server, Leepfrog CourseLeaf, Microsoft Entra ID) and its registration in the Crossref and ROR registries. Every entry below carries an x-operator saying who actually runs the thing described. No vendor contract is saved under CWRU''s name.'
finops:
- has_sources: true
  method: generated
  name: Case Western Reserve University Finops
  primary_unit: ''
  service_category: Education
  slug: case-western-reserve-university-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/case-western-reserve-university.png
jsonld:
- class_count: 14
  name: Case Western Reserve University Context
  property_count: 4
  slug: case-western-reserve-university-context
layout: provider
modified: '2026-09-01'
name: Case Western Reserve University
nav: Providers
network: true
overview: 'Case Western Reserve University is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Higher Education, University, Private Research University, and Association of American Universities.


  The Case Western Reserve University catalog on APIs.io includes 1 JSON-LD context.


  Case Western Reserve University''s developer surface includes documentation, engineering blog, support, authentication, and 22 more developer resources.'
plans:
- name: Case Western Reserve University Plans Pricing
  plan_count: 2
  slug: case-western-reserve-university-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Case Western Reserve University Rate Limits
  slug: case-western-reserve-university-rate-limits
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 18.4
      score: 17.2
      weight: 0.15
    base: 21.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.8
  coverage:
    artifact_dirs: 14
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 16.8
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/case-western-reserve-university/case-western-reserve-university-2026-06-20T174030.png
security:
- kind: authentication
  name: Case Western Reserve University Authentication
  slug: case-western-reserve-university-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Case Western Reserve University Domain Security
  slug: case-western-reserve-university-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: case-western-reserve-university
tags:
- Education
- Higher Education
- University
- Private Research University
- Association of American Universities
- Research
- Identity Federation
- Shibboleth
- SAML
- OAI-PMH
- Research Repository
- Library
- Course Catalog
- Crossref
- Cleveland
- Ohio
- United States
website: https://case.edu/
---
