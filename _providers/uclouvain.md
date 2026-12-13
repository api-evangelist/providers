---
access_model:
  confidence: high
  label: Free and keyless - no developer portal, no API keys; gated services use SAML federation
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probe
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.5
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: 'Open Data @ UCLouvain is the institution''s research-data repository, running Dataverse 6.8 on UCLouvain infrastructure at dataverse.uclouvain.be and minting DOIs under UCLouvain''s own Crossref prefix '
  name: Open Data @ UCLouvain -- Dataverse deployment (Native + Search API)
  slug: dataverse-native-api
- description: OAI-PMH 2.0 metadata-harvesting endpoint for the UCLouvain research-data repository. Identify returns repositoryName "Open Data @ UCLouvain Dataverse OAI Archive", adminEmail cism-support@uclouvain.be
  name: Open Data @ UCLouvain Dataverse OAI-PMH
  slug: dataverse-oai
- description: DIAL.pr, branded BOREAL, is UCLouvain's institutional repository for the research publications of its professors and staff. It runs DSpace-CRIS 8.1 (cris-2025.01.00) on the UCLouvain host research.dia
  name: DIAL.pr (BOREAL) -- DSpace-CRIS REST API
  slug: dial-pr-rest
- description: 'OAI-PMH 2.0 harvesting endpoint for DIAL.pr, UCLouvain''s research-publications repository. Identify returns repositoryName "Dial.pr", adminEmail bibsys@uclouvain.be, earliestDatestamp 2026-04-07 (the '
  name: DIAL.pr OAI-PMH
  slug: dial-pr-oai
- description: DIAL.mem is UCLouvain's institutional repository for master's theses, part of the DIAL (Digital Access to Libraries) family. It runs the same DSpace-CRIS 8.1 stack as DIAL.pr, on the UCLouvain host th
  name: DIAL.mem -- DSpace-CRIS REST API
  slug: dial-mem-rest
- description: OAI-PMH 2.0 harvesting endpoint for DIAL.mem, UCLouvain's master's-thesis repository. Identify returns repositoryName "Dial.mem", adminEmail bibsys@uclouvain.be, earliestDatestamp 2025-05-14. Institut
  name: DIAL.mem OAI-PMH
  slug: dial-mem-oai
- description: OER-UCLouvain is the institution's open educational resources repository, running DSpace JSPUI on oer.uclouvain.be (CNAME dspace.sipr.ucl.ac.be, UCLouvain's own SIPR infrastructure). Its OAI-PMH 2.0 e
  name: OER-UCLouvain OAI-PMH
  slug: oer-oai
- description: UCLouvain runs its own Shibboleth identity provider and publishes signed SAML 2.0 entity metadata at a stable, unauthenticated URL. entityID https://idp.uclouvain.be/idp/shibboleth, shibmd:Scope uclou
  name: UCLouvain Shibboleth Identity Provider -- SAML 2.0 metadata
  slug: identity-federation
- baseURL: https://orthanc.uclouvain.be/demo/
  baseurl_source: declared
  conformant_ops: 1
  description: The Instances API from UCLouvain — 51 operation(s) for instances.
  name: UCLouvain Instances API
  slug: uclouvain-instances-api
- baseURL: https://orthanc.uclouvain.be/demo/
  baseurl_source: declared
  conformant_ops: 0
  description: The Jobs API from UCLouvain — 7 operation(s) for jobs.
  name: UCLouvain Jobs API
  slug: uclouvain-jobs-api
- baseURL: https://orthanc.uclouvain.be/demo/
  baseurl_source: declared
  description: The Logs API from UCLouvain — 8 operation(s) for logs.
  name: UCLouvain Logs API
  slug: uclouvain-logs-api
- baseURL: https://orthanc.uclouvain.be/demo/
  baseurl_source: declared
  conformant_ops: 0
  description: The Networking API from UCLouvain — 37 operation(s) for networking.
  name: UCLouvain Networking API
  slug: uclouvain-networking-api
- baseURL: https://orthanc.uclouvain.be/demo/
  baseurl_source: declared
  conformant_ops: 0
  description: The Other API from UCLouvain — 6 operation(s) for other.
  name: UCLouvain Other API
  slug: uclouvain-other-api
- baseURL: https://orthanc.uclouvain.be/demo/
  baseurl_source: declared
  conformant_ops: 1
  description: The Patients API from UCLouvain — 32 operation(s) for patients.
  name: UCLouvain Patients API
  slug: uclouvain-patients-api
- baseURL: https://orthanc.uclouvain.be/demo/
  baseurl_source: declared
  conformant_ops: 1
  description: The Series API from UCLouvain — 33 operation(s) for series.
  name: UCLouvain Series API
  slug: uclouvain-series-api
- baseURL: https://orthanc.uclouvain.be/demo/
  baseurl_source: declared
  conformant_ops: 1
  description: The Studies API from UCLouvain — 34 operation(s) for studies.
  name: UCLouvain Studies API
  slug: uclouvain-studies-api
- baseURL: https://orthanc.uclouvain.be/demo/
  baseurl_source: declared
  conformant_ops: 1
  description: The System API from UCLouvain — 33 operation(s) for system.
  name: UCLouvain System API
  slug: uclouvain-system-api
- baseURL: https://orthanc.uclouvain.be/demo/
  baseurl_source: declared
  conformant_ops: 1
  description: The Tracking changes API from UCLouvain — 2 operation(s) for tracking changes.
  name: UCLouvain Tracking changes API
  slug: uclouvain-tracking-changes-api
artifact_total: 25
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://uclouvain.be/fr/rss.xml
- group: company
  title: ''
  type: Website
  url: https://uclouvain.be/en
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uclouvain
- group: company
  title: ''
  type: LinkedIn
  url: https://be.linkedin.com/school/uclouvain/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uclouvain.be/en/privacy
- group: other
  title: ''
  type: OpenData
  url: https://dataverse.uclouvain.be/
- group: other
  title: ''
  type: ResearchRepository
  url: https://research.dial.uclouvain.be/home
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.uclouvain.be/idp/shibboleth
- group: other
  title: ''
  type: ResearchComputing
  url: https://uclouvain.be/en/cism/cism-platform
- group: learn
  title: ''
  type: CourseCatalog
  url: https://uclouvain.be/en/study-programme
- group: other
  title: ''
  type: AIPolicy
  url: https://uclouvain.be/en/ai/documents
- group: build
  title: ''
  type: AITooling
  url: https://uclouvain.be/en/ai
- group: docs
  title: ''
  type: Documentation
  url: https://orthanc.uclouvain.be/book/
- group: docs
  title: ''
  type: APIReference
  url: https://orthanc.uclouvain.be/api/index.html
- group: design
  href: https://artifacts.apis.io/uclouvain/conformance/uclouvain-education-standards.yml
  title: ''
  type: Conformance
  url: conformance/uclouvain-education-standards.yml
- group: auth
  href: https://artifacts.apis.io/uclouvain/authentication/uclouvain-identity-federation.yml
  title: ''
  type: Authentication
  url: authentication/uclouvain-identity-federation.yml
- group: auth
  href: https://artifacts.apis.io/uclouvain/security/uclouvain-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/uclouvain-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/uclouvain/security/uclouvain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uclouvain-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/uclouvain/plans/uclouvain-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uclouvain-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uclouvain/rate-limits/uclouvain-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uclouvain-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uclouvain/finops/uclouvain-finops.yml
  title: ''
  type: FinOps
  url: finops/uclouvain-finops.yml
- group: other
  href: https://artifacts.apis.io/uclouvain/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/uclouvain/privacy/uclouvain-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uclouvain-privacy-policy.yml
created: '2026-06-03'
description: 'UCLouvain (Universite catholique de Louvain) is Belgium''s largest French-speaking university -- a private institution subsidised by public authorities, Catholic in identity, based in Louvain-la-Neuve with campuses in Brussels, Mons, Tournai, Charleroi and Namur, and ranked #203 in the QS World University Rankings 2025. Its programmable footprint is small, real, and mostly NOT its own engineering. UCLouvain operates no public developer portal, issues no API keys, and api.uclouvain.be answers 503 with no backend behind it. What it does operate, verified live on 2026-08-30: the Orthanc medical-imaging ecosystem -- a genuinely UCLouvain-authored open-source project run out of ICTEAM''s Health Informatics Lab, publishing a 239-path OpenAPI 3.0 contract and a public demo server; four OAI-PMH 2.0 repositories (Dataverse open data, DIAL.pr research publications, DIAL.mem master''s theses, OER-UCLouvain open educational resources); a SAML 2.0 / Shibboleth identity provider registered
  with the Belnet federation and exported to eduGAIN; and Crossref membership in its own right, minting DOIs under prefix 10.14428. Everything else that looks like a UCLouvain API is a product''s contract running on a UCLouvain host: the Dataverse 6.8 Native API and the DSpace-CRIS 8.1 REST API behind DIAL are recorded here as tenant deployments, not as UCLouvain''s contracts. An earlier profile of this repository credited UCLouvain with 36 OpenAPI definitions that were in fact one Dataverse product spec split by tag -- a contract eight institutions in this catalog ship identically. Those have been removed.'
examples:
- key_count: 7
  name: UCLouvain Orthanc System Example
  slug: uclouvain-orthanc-system-example
finops:
- has_sources: true
  method: derived
  name: UCLouvain Finops
  primary_unit: ''
  service_category: Education
  slug: uclouvain-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uclouvain.png
layout: provider
modified: '2026-10-06'
name: UCLouvain
nav: Providers
network: true
overview: 'UCLouvain publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Instances API, Jobs API, Logs API, and 15 more. Tagged areas include University, Higher Education, Education, Belgium, and Private Research University.


  The UCLouvain catalog on APIs.io includes 1 Spectral governance ruleset.


  UCLouvain''s developer surface includes documentation, API reference, authentication, and 20 more developer resources.'
plans:
- name: UCLouvain Plans Pricing
  plan_count: 2
  slug: uclouvain-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: UCLouvain Rate Limits
  slug: uclouvain-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: UCLouvain API Rules
  rule_count: 43
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 8
  slug: uclouvain-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 18.4
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.93
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 50.9
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 33.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 26.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/uclouvain/uclouvain-2026-06-20T195945.png
security:
- kind: domain-security
  name: UCLouvain Domain Security
  slug: uclouvain-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: UCLouvain Vulnerability Disclosure
  slug: uclouvain-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: uclouvain
tags:
- University
- Higher Education
- Education
- Belgium
- Private Research University
- Open Data
- Research Data
- Open Science
- Institutional Repository
- OAI-PMH
- Identity Federation
- Open Source
- Medical Imaging
- Library
website: https://uclouvain.be/en
---
