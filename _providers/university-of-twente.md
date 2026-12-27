---
access_model:
  confidence: high
  label: Free · public · no registration
  onboarding: unknown
  pricing: free
  public: true
  source:
  - openapi
  - probed
  trial: false
  try_now: true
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 33.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: University of Twente Agentic Access
  operation_count: 6
  slug: university-of-twente-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://energyapi.utwente.nl
  baseurl_source: declared
  description: The university's own API, and the only contract in this profile it wrote. A public, unauthenticated REST service on the university's own network (energyapi.utwente.nl, 130.89.3.170, ASP.NET Core / Kes
  name: University of Twente Energy API
  slug: energy-api
- description: The university's own SAML 2.0 identity provider, entityID https://sts.windows.net/723246a1-c3f5-43c5-acdc-43adb404ac4d/, running on a Microsoft Entra ID tenant in the EU region and registered in SURFc
  name: University of Twente SAML 2.0 Identity Provider (SURFconext)
  slug: saml-idp-surfconext
- description: A live Erasmus Without Paper discovery manifest served on a University of Twente hostname, declaring fifteen EWP APIs with every endpoint URL scoped to the HEI ID utwente.nl — institutions, organizati
  name: University of Twente Erasmus Without Paper Node
  slug: ewp-mobility-node
- description: 'The University Library registers DOIs with Crossref in the university''s own name. Crossref member 2372, "University Library/University of Twente", located AE Enschede, Netherlands, holding DOI prefix '
  name: University of Twente Library Crossref Membership
  slug: crossref-membership
- description: The university's research information system and publication repository, at research.utwente.nl with the back-office at ris.utwente.nl and persistent-URL resolvers at purl.utwente.nl and doc.utwente.n
  name: UT Research Information (Elsevier Pure)
  slug: pure-research-information
- description: The university's learning management system, canvas.utwente.nl, a CNAME to utwente-vanity.instructure.com. Its LTI 1.3 platform JWKS at /api/lti/security/jwks is public and returns three RS256 signing
  name: University of Twente Canvas LMS Tenant
  slug: canvas-lms
- description: The registrar and course-registration system. osiris.utwente.nl redirects to utwente.osiris-student.nl, an institution-specific subdomain on CACI's OSIRIS platform (213.206.219.219). This is where the
  name: University of Twente OSIRIS Student Information System
  slug: osiris-student-information
- description: 4TU.ResearchData is the research-data repository the University of Twente co-founded, hosted and governed by TU Delft on the open-source djehuty platform at data.4tu.nl. The university holds two named
  name: University of Twente collections in 4TU.ResearchData
  slug: 4tu-researchdata
- description: A machine-readable study-programme document the university serves from its own web root at www.utwente.nl/llms.txt, addressed explicitly at language models. It carries organisation identity, English a
  name: University of Twente llms.txt Programme Catalog
  slug: llms-txt
- baseURL: https://energyapi.utwente.nl
  baseurl_source: declared
  description: The Dashboard API from University of Twente — 1 operation(s) for dashboard.
  name: University of Twente Dashboard API
  slug: university-of-twente-dashboard-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/university-of-twente/agentic-access/university-of-twente-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/university-of-twente-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/university-of-twente/rules/university-of-twente-rules.yml
  title: ''
  type: Spectral
  url: rules/university-of-twente-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-twente/rules/university-of-twente-openapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/university-of-twente-openapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-twente/json-ld/university-of-twente-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-twente-context.jsonld
- group: agent
  href: https://artifacts.apis.io/university-of-twente/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/university-of-twente/data-model/university-of-twente-data-model.yml
  title: ''
  type: DataModel
  url: data-model/university-of-twente-data-model.yml
- group: design
  href: https://artifacts.apis.io/university-of-twente/errors/university-of-twente-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/university-of-twente-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/university-of-twente/well-known/university-of-twente-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/university-of-twente-security.txt
- group: agent
  href: https://artifacts.apis.io/university-of-twente/well-known/university-of-twente-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/university-of-twente-well-known.yml
- group: other
  href: https://artifacts.apis.io/university-of-twente/hosts/university-of-twente-hosts.yml
  title: ''
  type: Hosts
  url: hosts/university-of-twente-hosts.yml
- group: build
  href: https://artifacts.apis.io/university-of-twente/integrations/university-of-twente-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/university-of-twente-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/university-of-twente/vendors/university-of-twente-vendors.yml
  title: ''
  type: Vendors
  url: vendors/university-of-twente-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.utwente.nl/en/News
- group: company
  title: ''
  type: Website
  url: https://www.utwente.nl/en/
- group: docs
  title: ''
  type: APIReference
  url: https://energyapi.utwente.nl/
- group: other
  title: ''
  type: OpenData
  url: https://energydata.utwente.nl/
- group: docs
  title: ''
  type: Documentation
  url: https://www.utwente.nl/en/sustainability/sustainability-on-campus/resources/open-data/
- group: other
  title: ''
  type: IdentityFederation
  url: https://metadata.surfconext.nl/idps-metadata.xml
- group: other
  title: ''
  type: ResearchRepository
  url: https://research.utwente.nl/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.utwente.nl/llms.txt
- group: build
  title: ''
  type: LibraryCatalog
  url: https://www.utwente.nl/en/service-portal/university-library/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.utwente.nl/en/service-portal/dossiers/ai/
- group: build
  title: ''
  type: AITooling
  url: https://www.utwente.nl/en/cyber-safety/ai-act/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/utwente
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/utwente-fmt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.utwente.nl/en/about-our-website/disclaimer/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.utwente.nl/en/about-our-website/
- group: auth
  title: ''
  type: Security
  url: https://www.utwente.nl/en/cyber-safety/
- group: auth
  href: https://artifacts.apis.io/university-of-twente/security/university-of-twente-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/university-of-twente-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/university-of-twente/security/university-of-twente-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-twente-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://www.utwente.nl/en/service-portal/
- group: company
  title: ''
  type: Blog
  url: https://www.utwente.nl/en/news/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-twente/
- group: commercial
  href: https://artifacts.apis.io/university-of-twente/plans/university-of-twente-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-twente-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-twente/rate-limits/university-of-twente-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-twente-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-twente/finops/university-of-twente-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-twente-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-twente/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-twente/terms/university-of-twente-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/university-of-twente-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/university-of-twente/privacy/university-of-twente-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-twente-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/university-of-twente/eligibility/university-of-twente-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/university-of-twente-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/university-of-twente/ai-preferences/university-of-twente-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/university-of-twente-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-twente/data-license/university-of-twente-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/university-of-twente-data-license.yml
created: '2026-06-03'
description: 'The University of Twente (Universiteit Twente, UT), founded in 1961 in Enschede, Netherlands, is a public technical research university. Its programmable footprint is small but, unusually for this cohort, not empty and not borrowed: the university operates one API of its own. The University of Twente Energy API at energyapi.utwente.nl publishes an OpenAPI 3.0.1 contract and a Swagger UI, requires no authentication, and serves historical electricity, gas, heat, water and solar metering for 103 named campus resources — with a CO2-equivalent mode computed against the Dutch national energy mix — from the university''s own network. It backs the public Energy Data Platform at energydata.utwente.nl. Around that single owned contract, everything else is a relationship rather than an engineering artifact, and is recorded as such. The university runs its own SAML 2.0 identity provider on a Microsoft Entra ID tenant, registered in the SURFconext national federation with the Shibboleth
  scope utwente.nl — the strongest institution-operated surface it has after the Energy API. Its library is a Crossref member in its own name (prefix 10.3990). It publishes a live Erasmus Without Paper node declaring fifteen student-mobility APIs scoped to HEI ID utwente.nl. Its research information system, learning management system, student information system and research-data repository are all tenancies on Elsevier Pure, Instructure Canvas, CACI OSIRIS and 4TU.ResearchData respectively — real institutional facts, none of them the university''s contract. There is no central developer portal, no API catalog and no published terms for the one API that exists. A previously catalogued OAI-PMH endpoint on the Pure host was re-probed on 2026-09-01 and does not respond; that claim has been corrected rather than carried forward.'
examples:
- key_count: 10
  name: University of Twente Energy Dashboard Example
  slug: university-of-twente-energy-dashboard-example
- key_count: 10
  name: University of Twente Energy Resources Example
  slug: university-of-twente-energy-resources-example
- key_count: 10
  name: University of Twente Energy Series Example
  slug: university-of-twente-energy-series-example
finops:
- has_sources: true
  method: generated
  name: University of Twente Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-twente-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-twente.png
json_schemas:
- name: Building
  property_count: 2
  slug: building
- name: Dashboard
  property_count: 3
  slug: dashboard
- name: Data Point
  property_count: 3
  slug: data-point
- name: Energy Response
  property_count: 2
  slug: energy
- name: Measure
  property_count: 3
  slug: measure
- name: Resource Response
  property_count: 2
  slug: resource
- name: Result
  property_count: 2
  slug: result
- name: Saving
  property_count: 5
  slug: saving
- name: Dashboard
  property_count: 3
  slug: university-of-twente-dashboard
jsonld:
- class_count: 16
  name: University Of Twente Context
  property_count: 4
  slug: university-of-twente-context
layout: provider
modified: '2026-09-01'
name: University of Twente
nav: Providers
network: true
overview: 'University of Twente publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Energy API, Dashboard API, and 8 more. Tagged areas include University, Higher Education, Education, Technical University, and Netherlands.


  The University of Twente catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  University of Twente''s developer surface includes API reference, documentation, support, engineering blog, and 38 more developer resources.'
plans:
- name: University of Twente Plans Pricing
  plan_count: 2
  slug: university-of-twente-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: University of Twente Rate Limits
  slug: university-of-twente-rate-limits
rules:
- authorship: generated
  effective_rule_count: 11
  extends: []
  name: University of Twente — openapi rules
  rule_count: 11
  severity_counts:
    error: 1
    hint: 0
    info: 4
    warn: 6
  slug: university-of-twente-openapi-spectral-rules
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: University of Twente API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: university-of-twente-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.28
      facet: regulatory
      mean: 18.4
      score: 40.3
      weight: 0.15
    base: 42.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.82
  coverage:
    artifact_dirs: 42
    catalog_earned: 55.2
    catalog_earned_first_party: 0.0
    catalog_gap: 59.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 59.9
    developer_ergonomics: 29.5
    discoverability: 76.8
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 40.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/university-of-twente/university-of-twente-2026-06-20T200328.png
security:
- kind: authentication
  name: University of Twente Authentication
  slug: university-of-twente-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: University of Twente Domain Security
  slug: university-of-twente-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: University of Twente Vulnerability Disclosure
  slug: university-of-twente-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: university-of-twente
tags:
- University
- Higher Education
- Education
- Technical University
- Netherlands
- Europe
- Open Data
- Energy
- Sustainability
- Research Data
- Identity Federation
- Student Mobility
- Open Science
website: https://www.utwente.nl/en/
---
