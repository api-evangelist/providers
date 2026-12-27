---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Open, unauthenticated bulk data files covering every current Australian Airworthiness Directive (AD). combinedadweb.json lists all current ADs with aircraft and equipment references; adweb.csv lists a
  name: CASA Airworthiness Directives Data Files
  slug: casa-airworthiness-directives-data
- description: The complete Australian Civil Aircraft Register published as a daily comma-delimited data file (acrftreg.csv, approximately 7.6MB) and a zip compressed equivalent (acrftreg.zip, approximately 1MB). CA
  name: Australian Civil Aircraft Register Data Files
  slug: casa-aircraft-register-data
- description: A partner-only API that supplies CASA advisories, notifications and geospatial map data to drone safety applications, and processes Automated Airspace Authorisations for Sydney Harbour (R405A/B) and t
  name: CASA RPAS Digital Platform API
  slug: casa-rpas-digital-platform
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/casa-aviation/mcp/casa-aviation-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/casa-aviation-mcp.yml
- group: design
  href: https://artifacts.apis.io/casa-aviation/vocabulary/casa-aviation-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/casa-aviation-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/casa-aviation/examples/casa-aviation-aircraft-register-examples.json
  title: ''
  type: Examples
  url: examples/casa-aviation-aircraft-register-examples.json
- group: agent
  href: https://artifacts.apis.io/casa-aviation/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.casa.gov.au/aircraft/aircraft-registration/data-files-registered-aircraft/downloading-and-using-our-data-files
- group: auth
  href: https://artifacts.apis.io/casa-aviation/security/casa-aviation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/casa-aviation-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/casa-aviation/security/casa-aviation-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/casa-aviation-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.casa.gov.au/about-us/reporting-and-accountability/external-security-vulnerability-disclosure-program
- group: auth
  href: https://artifacts.apis.io/casa-aviation/authentication/casa-aviation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/casa-aviation-authentication.yml
- group: design
  href: https://artifacts.apis.io/casa-aviation/conventions/casa-aviation-conventions.yml
  title: ''
  type: Conventions
  url: conventions/casa-aviation-conventions.yml
- group: design
  href: https://artifacts.apis.io/casa-aviation/lifecycle/casa-aviation-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/casa-aviation-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://my.casa.gov.au/outage/
- group: design
  href: https://artifacts.apis.io/casa-aviation/conformance/casa-aviation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/casa-aviation-conformance.yml
- group: design
  href: https://artifacts.apis.io/casa-aviation/errors/casa-aviation-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/casa-aviation-problem-types.yml
- group: design
  href: https://artifacts.apis.io/casa-aviation/data-model/casa-aviation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/casa-aviation-data-model.yml
- group: build
  href: https://artifacts.apis.io/casa-aviation/packages/casa-aviation-packages.yml
  title: ''
  type: Packages
  url: packages/casa-aviation-packages.yml
- group: agent
  href: https://artifacts.apis.io/casa-aviation/llms/casa-aviation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/casa-aviation-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.casa.gov.au/
- group: docs
  title: ''
  type: Documentation
  url: https://www.casa.gov.au/aircraft/aircraft-registration/data-files-registered-aircraft
- group: start
  title: ''
  type: Portal
  url: https://my.casa.gov.au/
- group: operate
  title: ''
  type: Support
  url: https://www.casa.gov.au/about-us/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.casa.gov.au/sites/default/files/2021-09/rpas-platform-terms-conditions.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.casa.gov.au/about-us/about-website/privacy-statement
- group: company
  title: ''
  type: Blog
  url: https://www.casa.gov.au/about-us/news-media-releases-and-speeches
- group: company
  title: ''
  type: BlogRSS
  url: https://www.casa.gov.au/rss.xml
- group: operate
  title: ''
  type: Contact
  url: https://www.casa.gov.au/about-us/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/civil-aviation-safety-authority-casa-/
- group: learn
  title: ''
  type: YouTube
  url: http://www.youtube.com/user/casabriefing
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/CivilAviationSafetyAuthority
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/casabriefing
created: '2026-07-28'
description: 'The Civil Aviation Safety Authority (CASA) is Australia''s independent statutory aviation safety regulator, established under the Civil Aviation Act 1988. It maintains the Australian Civil Aircraft Register (VH- marks), issues Airworthiness Directives, licenses flight crew and maintenance organisations, certifies air operators, and regulates drone and RPAS operations. CASA sits entirely OUTSIDE the travel distribution chain — it is a safety regulator, not a distributor, so it has no GDS, NDC, channel-manager or OTA position, and airline fare distribution, full-content agreements and consumer disclosure are not CASA functions. Its API posture is split and honest: two genuinely open, no-key, documented bulk data products (the full Airworthiness Directives listing as JSON/CSV and the complete civil aircraft register as a daily CSV, both served from services.casa.gov.au), and one approval-gated partner API — the CASA RPAS Digital Platform at data.casa.rpasplatform.net — whose endpoints
  are named in public PDFs but require a service account, a signed four-year agreement, a CASA onboarding check-out and a paid Airservices Australia airspace data licence. There is no self-serve developer portal, no OpenAPI, and new RPAS Platform onboarding is currently paused pending Airservices'' Flight Information Management System.'
examples:
- key_count: 3
  name: Civil Aviation Safety Authority (CASA) Aircraft Register Examples
  slug: casa-aviation-aircraft-register-examples
- key_count: 3
  name: Civil Aviation Safety Authority (CASA) Airworthiness Directives Examples
  slug: casa-aviation-airworthiness-directives-examples
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: CASA Airworthiness Directive listing row (adweb.csv) and series row (folder.csv)
  property_count: 0
  slug: casa-aviation-ad-listing-row.schema
- name: Australian Civil Aircraft Register row (acrftreg.csv)
  property_count: 44
  slug: casa-aviation-aircraft-register-row.schema
- name: CASA Airworthiness Directive record (combinedadweb.json)
  property_count: 1
  slug: casa-aviation-airworthiness-directive.schema
layout: provider
mcp_servers:
- description: CASA operates no MCP server. No hosted or remote MCP endpoint is published, no MCP entry exists in any public registry, and there is no OpenAPI to derive a candidate tool list from. No `MCPServer` poi
  name: Civil Aviation Safety Authority (CASA) MCP Server
  slug: casa-aviation-mcp-yml
modified: '2026-07-28'
name: Civil Aviation Safety Authority (CASA)
nav: Providers
network: true
overview: 'Civil Aviation Safety Authority (CASA) is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Australia, Aviation, Airports, and Government.


  Civil Aviation Safety Authority (CASA)''s developer surface includes code examples, getting-started guide, authentication, documentation, developer portal, support, engineering blog, and 23 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.08
      facet: regulatory
      mean: 13.3
      score: 27.2
      weight: 0.15
    base: 22.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.64
  coverage:
    artifact_dirs: 18
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 8.3
    contract_quality: 11.7
    developer_ergonomics: 36.6
    discoverability: 71.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 24.6
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/casa-aviation/casa-aviation-2026-08-07T163248.png
security:
- kind: authentication
  name: Civil Aviation Safety Authority (CASA) Authentication
  slug: casa-aviation-authentication
  summary_line: none/service-account · 2 schemes
- kind: domain-security
  name: Civil Aviation Safety Authority (CASA) Domain Security
  slug: casa-aviation-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Civil Aviation Safety Authority (CASA) Vulnerability Disclosure
  slug: casa-aviation-vulnerability-disclosure
  summary_line: disclosure policy published
skill_count: 3
skills:
- name: Ingest the Australian civil aircraft register
  slug: casa-aviation-ingest-aircraft-register
  url: https://artifacts.apis.io/casa-aviation/skills/casa-aviation-ingest-aircraft-register.md
- name: Look up Australian Airworthiness Directives and fetch the AD document
  slug: casa-aviation-lookup-airworthiness-directives
  url: https://artifacts.apis.io/casa-aviation/skills/casa-aviation-lookup-airworthiness-directives.md
- name: Qualify for CASA RPAS Digital Platform access
  slug: casa-aviation-rpas-platform-access
  url: https://artifacts.apis.io/casa-aviation/skills/casa-aviation-rpas-platform-access.md
slug: casa-aviation
tags:
- Travel
- Australia
- Aviation
- Airports
- Government
- Regulator
- Aviation Safety
- Open Data
- Drones
website: https://www.casa.gov.au/
---
