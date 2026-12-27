---
access_model:
  confidence: high
  label: Free and anonymous for repository read surfaces; every other surface requires an AUB account
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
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
api_count: 11
apis:
- description: Anonymous HAL/JSON REST API for AUB ScholarWorks, AUB's institutional repository, running DSpace 9.1 on AUB's own host. The service root self-describes as dspaceName "AUB ScholarWorks", dspaceServer h
  name: AUB ScholarWorks DSpace REST API
  slug: scholarworks-rest
- description: OAI-PMH 2.0 metadata harvesting endpoint for AUB ScholarWorks. Identify returns repositoryName "AUB ScholarWorks", repositoryIdentifier scholarworks.aub.edu.lb, adminEmail scholarworks@aub.edu.lb, ear
  name: AUB ScholarWorks OAI-PMH
  slug: scholarworks-oai
- description: AUB's own Shibboleth SAML 2.0 identity provider, the front door to campus single sign-on. The metadata endpoint serves a signed EntityDescriptor with entityID https://idp.aub.edu.lb/idp/shibboleth, sh
  name: AUB Shibboleth Identity Provider (SAML 2.0)
  slug: shibboleth-idp
- description: AUB's identity provider is registered in InCommon, the United States research and education identity federation, and is resolvable through the InCommon per-entity metadata (MDQ) service. Probed 2026-0
  name: InCommon federation registration (AUB IdP)
  slug: incommon-federation
- description: AUB's learning management system is a Moodle instance the university hosts itself at lms.aub.edu.lb (moodle.aub.edu.lb is a CNAME to it), fronted by an AWS load balancer in the AUB account. The Moodle
  name: AUB Moodle Web Services (REST)
  slug: moodle-webservices
- description: AUB's Moodle is configured as an IMS Global LTI 1.3 / LTI Advantage platform, and two of its platform endpoints are publicly reachable without credentials. The public JWKS at /mod/lti/certs.php return
  name: AUB Moodle LTI 1.3 platform endpoints
  slug: moodle-lti-platform
- description: AUB is a Crossref member in its own right — member id 13566, primary name "American University of Beirut", DOI prefix 10.63014. Probed against the Crossref REST API on 2026-09-01, the membership is re
  name: Crossref membership (AUB)
  slug: crossref-member
- description: AUB holds Handle System prefix 10938, the persistent identifier namespace behind every AUB ScholarWorks record — the repository's OAI sample identifier is oai:scholarworks.aub.edu.lb:10938/1234. Verif
  name: Handle System prefix 10938 (AUB ScholarWorks)
  slug: handle-prefix
- description: The American University of Beirut is registered in the Research Organization Registry as https://ror.org/04pznsd21. Three related AUB entities carry their own ROR identifiers — AUB Medical Center (00w
  name: ROR registration (AUB)
  slug: ror-record
- description: 'AUB''s library discovery and library services platform are Ex Libris products under AUB-specific tenancies: aub.primo.exlibrisgroup.com and aub.alma.exlibrisgroup.com both CNAME into Ex Libris''s eu06 r'
  name: AUB Libraries discovery and management (Ex Libris Primo / Alma)
  slug: library-discovery
- description: AUB Libraries runs a Springshare LibGuides estate at aub.edu.lb.libguides.com under site_id 4901 — the guides are AUB-authored (the ScholarWorks guide, an Artificial Intelligence guide, the A-Z databa
  name: AUB Libraries LibGuides (Springshare)
  slug: libguides
artifact_total: 17
common:
- group: company
  title: ''
  type: Website
  url: https://www.aub.edu.lb/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aub.edu.lb/Pages/privacy.aspx
- group: operate
  title: ''
  type: Support
  url: https://servicedesk.aub.edu.lb/TDClient/1398/Portal/Home/
- group: docs
  title: ''
  type: Documentation
  url: https://aub.edu.lb.libguides.com/AUB-Scholarworks
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AUB-CMPS
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/american-university-of-beirut
- group: other
  title: ''
  type: ResearchRepository
  url: https://scholarworks.aub.edu.lb/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://aub.primo.exlibrisgroup.com/
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.aub.edu.lb/idp/shibboleth
- group: auth
  href: https://artifacts.apis.io/aub/authentication/aub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aub-authentication.yml
- group: design
  href: https://artifacts.apis.io/aub/conformance/aub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aub-conformance.yml
- group: auth
  href: https://artifacts.apis.io/aub/security/aub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aub-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/aub/plans/aub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aub/rate-limits/aub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aub/finops/aub-finops.yml
  title: ''
  type: FinOps
  url: finops/aub-finops.yml
- group: other
  href: https://artifacts.apis.io/aub/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/aub/privacy/aub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aub-privacy-policy.yml
created: '2026-06-03'
description: The American University of Beirut is a private, non-profit research university in Beirut, Lebanon, chartered in New York State and founded in 1866. AUB publishes no developer portal, no API gateway and no institution-authored API contract of any kind — every machine-readable surface it operates is a standards-based deployment of third-party software running on AUB's own hosts, and that distinction is the whole of this profile. Four such surfaces were verified live on 2026-09-01. AUB ScholarWorks (scholarworks.aub.edu.lb) is an AUB-hosted DSpace 9.1 institutional repository holding 24,318 items across 25 communities, serving an anonymous HAL/JSON REST API and an OAI-PMH 2.0 endpoint with thirteen metadata formats. AUB runs its own Shibboleth SAML 2.0 identity provider at idp.aub.edu.lb, scoped aub.edu.lb, and — the strongest institution-operated surface it has — that IdP is registered in InCommon and resolvable through the InCommon MDQ service with the REFEDS Sirtfi entity category
  asserted. AUB's learning management system is an AUB-hosted Moodle at lms.aub.edu.lb whose Web Services REST endpoint answers anonymously with a structured invalidtoken error and whose LTI 1.3 platform JWKS and token endpoints are publicly reachable. AUB is a Crossref member (id 13566, prefix 10.63014), holds Handle prefix 10938 and is registered in ROR as 04pznsd21. Its library discovery and management stack (Ex Libris Primo and Alma), its LibGuides estate (Springshare, site 4901) and its Ellucian Banner student information system are vendor tenancies recorded here as relationships, with no vendor contract saved under AUB's name.
finops:
- has_sources: true
  method: generated
  name: American University of Beirut Finops
  primary_unit: ''
  service_category: Education
  slug: aub-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aub.png
jsonld:
- class_count: 11
  name: Aub Context
  property_count: 5
  slug: aub-context
layout: provider
modified: '2026-09-01'
name: American University of Beirut
nav: Providers
network: true
overview: 'American University of Beirut is listed with 11 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include University, Higher Education, Education, Lebanon, and Middle East.


  The American University of Beirut catalog on APIs.io includes 1 JSON-LD context.


  American University of Beirut''s developer surface includes support, documentation, authentication, and 14 more developer resources.'
plans:
- name: American University of Beirut Plans Pricing
  plan_count: 2
  slug: aub-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: American University of Beirut Rate Limits
  slug: aub-rate-limits
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 18.4
      score: 15.0
      weight: 0.15
    base: 20.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.7
  coverage:
    artifact_dirs: 13
    catalog_earned: 47.0
    catalog_earned_first_party: 0.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 16.8
    developer_ergonomics: 25.6
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - lebanon
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
    - north-america
  previous_composite: 19.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aub/aub-2026-06-20T172544.png
security:
- kind: authentication
  name: American University of Beirut Authentication
  slug: aub-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: American University of Beirut Domain Security
  slug: aub-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: aub
tags:
- University
- Higher Education
- Education
- Lebanon
- Middle East
- Private Research University
- Research
- Research Data
- Open Access
- Library
- Institutional Repository
- Identity Federation
- LMS
website: https://www.aub.edu.lb/
---
