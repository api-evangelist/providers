---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: true
  source:
  - plans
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
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 27.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Khalifa University operates its own Microsoft Entra ID tenant for the ku.ac.ae namespace — tenant id 08fe1c0a-19f5-4f24-a662-fdd5dd460025, getuserrealm.srf reporting NameSpaceType=Managed, DomainName=
  name: Khalifa University Identity Federation (Microsoft Entra ID)
  slug: entra-identity-federation
- description: 'The public WordPress REST API (wp-json) of the Khalifa University website at www.ku.ac.ae: the route index of the site''s content management system, catalogued as one site surface rather than as separa'
  name: Khalifa University Website (WordPress REST)
  slug: ku-ac-ae-website-wordpress-rest
- description: 'Khalifa University''s CRIS and research portal, Khazna, is an Elsevier Pure tenancy: khazna.ku.ac.ae is a CNAME to khalifauniversity.elsevierpure.com, which is a CNAME to eu.prod.elsevierpure.com. The '
  name: Khazna Research Portal (Elsevier Pure tenant)
  slug: khazna-pure
- description: Khalifa University's learning management system is an Anthology Blackboard Learn SaaS tenancy named "khalifauni". elearn.ku.ac.ae is a CNAME to khalifauni.blackboard.com, which resolves into learn.5e7
  name: Blackboard Learn (khalifauni tenant)
  slug: blackboard-learn
- description: Library discovery runs on an Ex Libris Primo VE tenancy at khalifa.primo.exlibrisgroup.com with view id 971KUOSTAR_INST:KU — the institution code still carrying the legacy KUSTAR name. Probed 2026-09-
  name: Library Discovery (Ex Libris Primo VE tenant)
  slug: primo-discovery
- description: Three Springshare tenancies serve the Khalifa University library. library.ku.ac.ae is a CNAME to region-us.libguides.com (LibGuides; page title "Library Home - LibGuides at Khalifa University of Scien
  name: Library Web, Calendar and Reference (Springshare tenant)
  slug: springshare
- description: Off-campus access to licensed library resources runs on an OCLC EZproxy tenancy under the named account khalifa.idm.oclc.org (HTTP 200 on /login, probed 2026-09-01). Proxied database links appear thro
  name: Off-Campus Access (OCLC EZproxy tenant)
  slug: ezproxy
- description: Khalifa University of Science and Technology is registered in the Research Organization Registry as https://ror.org/05hffr360, with the alternate names KUSTAR and Khalifa University and country United
  name: ROR Registration
  slug: ror
- description: Public open-source repositories from the Khalifa University Center for Autonomous Robotic Systems (KUCARS) — 71 public repos covering coverage path planning, soft manipulator dynamics, collision detec
  name: KUCARS Open-Source Robotics Research (GitHub)
  slug: kucars
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: OAI-PMH 2.0 verbs supported by the Khazna repository.
  name: Khalifa University Oai Pmh API
  slug: khalifa-oai-pmh-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The Activity API from Khalifa University, for activity.
  name: Khalifa University Activity API
  slug: khalifa-activity-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The Application API from Khalifa University, for application.
  name: Khalifa University Application API
  slug: khalifa-application-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The authorCollaboration API from Khalifa University, for authorcollaboration.
  name: Khalifa University Author Collaboration API
  slug: khalifa-authorcollaboration-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The award API from Khalifa University, for award.
  name: Khalifa University Award API
  slug: khalifa-award-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The classificationScheme API from Khalifa University, for classificationscheme.
  name: Khalifa University Classification Scheme API
  slug: khalifa-classificationscheme-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The concept API from Khalifa University, for concept.
  name: Khalifa University Concept API
  slug: khalifa-concept-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The conferenceSeries API from Khalifa University, for conferenceseries.
  name: Khalifa University Conference Series API
  slug: khalifa-conferenceseries-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The Contract API from Khalifa University, for contract.
  name: Khalifa University Contract API
  slug: khalifa-contract-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The course API from Khalifa University, for course.
  name: Khalifa University Course API
  slug: khalifa-course-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The dataSet API from Khalifa University, for dataset.
  name: Khalifa University Data Set API
  slug: khalifa-dataset-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The Education API from Khalifa University, for education.
  name: Khalifa University Education API
  slug: khalifa-education-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The Equipment API from Khalifa University, for equipment.
  name: Khalifa University Equipment API
  slug: khalifa-equipment-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The ethicalReview API from Khalifa University, for ethicalreview.
  name: Khalifa University Ethical Review API
  slug: khalifa-ethicalreview-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The Event API from Khalifa University, for event.
  name: Khalifa University Event API
  slug: khalifa-event-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The externalOrganization API from Khalifa University, for externalorganization.
  name: Khalifa University External Organization API
  slug: khalifa-externalorganization-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The externalPerson API from Khalifa University, for externalperson.
  name: Khalifa University External Person API
  slug: khalifa-externalperson-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The fingerprint API from Khalifa University, for fingerprint.
  name: Khalifa University Fingerprint API
  slug: khalifa-fingerprint-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The fundingOpportunity API from Khalifa University, for fundingopportunity.
  name: Khalifa University Funding Opportunity API
  slug: khalifa-fundingopportunity-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The Impact API from Khalifa University, for impact.
  name: Khalifa University Impact API
  slug: khalifa-impact-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The Journal API from Khalifa University, for journal.
  name: Khalifa University Journal API
  slug: khalifa-journal-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The keywordGroupConfiguration API from Khalifa University, for keywordgroupconfiguration.
  name: Khalifa University Keyword Group Configuration API
  slug: khalifa-keywordgroupconfiguration-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The Milestone API from Khalifa University, for milestone.
  name: Khalifa University Milestone API
  slug: khalifa-milestone-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The Organization API from Khalifa University, for organization.
  name: Khalifa University Organization API
  slug: khalifa-organization-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The Person API from Khalifa University, for person.
  name: Khalifa University Person API
  slug: khalifa-person-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The personExpertise API from Khalifa University, for personexpertise.
  name: Khalifa University Person Expertise API
  slug: khalifa-personexpertise-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The pressMedia API from Khalifa University, for pressmedia.
  name: Khalifa University Press Media API
  slug: khalifa-pressmedia-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The prize API from Khalifa University, for prize.
  name: Khalifa University Prize API
  slug: khalifa-prize-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The Project API from Khalifa University, for project.
  name: Khalifa University Project API
  slug: khalifa-project-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The publisher API from Khalifa University, for publisher.
  name: Khalifa University Publisher API
  slug: khalifa-publisher-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The researchOutput API from Khalifa University, for researchoutput.
  name: Khalifa University Research Output API
  slug: khalifa-researchoutput-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The Role API from Khalifa University, for role.
  name: Khalifa University Role API
  slug: khalifa-role-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The semester API from Khalifa University, for semester.
  name: Khalifa University Semester API
  slug: khalifa-semester-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The specialization API from Khalifa University, for specialization.
  name: Khalifa University Specialization API
  slug: khalifa-specialization-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The studentProject API from Khalifa University, for studentproject.
  name: Khalifa University Student Project API
  slug: khalifa-studentproject-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The studentThesis API from Khalifa University, for studentthesis.
  name: Khalifa University Student Thesis API
  slug: khalifa-studentthesis-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The thesaurus API from Khalifa University, for thesaurus.
  name: Khalifa University Thesaurus API
  slug: khalifa-thesaurus-api
- baseURL: https://khazna.ku.ac.ae/ws/oai
  baseurl_source: declared
  description: The User API from Khalifa University, for user.
  name: Khalifa University User API
  slug: khalifa-user-api
artifact_total: 55
common:
- group: company
  title: ''
  type: Website
  url: https://www.ku.ac.ae
- group: company
  title: ''
  type: Blog
  url: https://www.ku.ac.ae/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ku.ac.ae/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.ku.ac.ae/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ku.ac.ae/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ku.ac.ae/disclaimer
- group: other
  title: ''
  type: ResearchRepository
  url: https://khazna.ku.ac.ae
- group: build
  title: ''
  type: LibraryCatalog
  url: https://khalifa.primo.exlibrisgroup.com/discovery/search?vid=971KUOSTAR_INST:KU
- group: build
  title: ''
  type: Library
  url: https://library.ku.ac.ae/lib
- group: other
  title: ''
  type: IdentityFederation
  url: https://login.microsoftonline.com/ku.ac.ae/v2.0/.well-known/openid-configuration
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kucars
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/khalifauniversity/
- group: auth
  href: https://artifacts.apis.io/khalifa/authentication/khalifa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/khalifa-authentication.yml
- group: design
  href: https://artifacts.apis.io/khalifa/conformance/khalifa-education-standards-conformance.yml
  title: ''
  type: Conformance
  url: conformance/khalifa-education-standards-conformance.yml
- group: auth
  href: https://artifacts.apis.io/khalifa/security/khalifa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/khalifa-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/khalifa/plans/khalifa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/khalifa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/khalifa/rate-limits/khalifa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/khalifa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/khalifa/finops/khalifa-finops.yml
  title: ''
  type: FinOps
  url: finops/khalifa-finops.yml
- group: other
  href: https://artifacts.apis.io/khalifa/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/khalifa/terms/khalifa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/khalifa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/khalifa/privacy/khalifa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/khalifa-privacy-policy.yml
created: '2026-06-03'
description: 'Khalifa University of Science and Technology is a research-intensive public university in Abu Dhabi, United Arab Emirates (ROR 05hffr360), formed from the 2017 merger of KUSTAR, the Masdar Institute and the Petroleum Institute. Its programmable footprint is small, real, and almost entirely indirect. Two surfaces are genuinely institution-operated: an OAI-PMH 2.0 endpoint for the Khazna research portal at khazna.ku.ac.ae/ws/oai, live and anonymous with an institution admin contact, and the university''s own Microsoft Entra ID tenant for the ku.ac.ae namespace, which issues OpenID Connect and SAML 2.0 for institution systems. A third, partial surface is the WordPress REST API on www.ku.ac.ae, whose discovery root and a handful of routes answer publicly while the core collections are closed with HTTP 401. Everything else a search turns up is a vendor contract running under the university''s name: Khazna itself is an Elsevier Pure tenant (khazna.ku.ac.ae CNAMEs to khalifauniversity.elsevierpure.com)
  and Elsevier''s own Pure API spec is served from that host; the LMS is a Blackboard Learn tenant behind elearn.ku.ac.ae; discovery is Ex Libris Primo VE; the library web presence, calendar and ask-a-librarian service are Springshare; off-campus access is OCLC EZproxy. Those relationships are recorded here as tenancies. None of their contracts are catalogued as Khalifa''s. There is no central developer portal, no published API program, no open-data portal, and no institution-operated API reference.'
examples:
- key_count: 3
  name: Khalifa University Entra Openid Configuration
  slug: khalifa-entra-openid-configuration
finops:
- has_sources: true
  method: generated
  name: Khalifa University Finops
  primary_unit: ''
  service_category: Education
  slug: khalifa-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/khalifa.png
jsonld:
- class_count: 14
  name: Khalifa Context
  property_count: 2
  slug: khalifa-context
layout: provider
modified: '2026-09-01'
name: Khalifa University
nav: Providers
network: true
overview: 'Khalifa University publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 47 APIs, including Oai Pmh API, Activity API, Application API, and 44 more. Tagged areas include University, Higher Education, Education, Research, and Research Data.


  The Khalifa University catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Khalifa University''s developer surface includes engineering blog, support, authentication, and 18 more developer resources.'
plans:
- name: Khalifa University Plans Pricing
  plan_count: 2
  slug: khalifa-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: Khalifa University Rate Limits
  slug: khalifa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Khalifa University API Rules
  rule_count: 60
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 17
  slug: khalifa-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 18.4
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.3
  coverage:
    artifact_dirs: 18
    catalog_earned: 43.5
    catalog_earned_first_party: 0.0
    catalog_gap: 71.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 64.3
    developer_ergonomics: 34.9
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 36.3
  provenance:
    conformance: first-party
    contracts:
      callable: 2.6
      derived: 1
      marker_coverage: 100.0
      total: 38
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/khalifa/khalifa-2026-06-20T184031.png
security:
- kind: authentication
  name: Khalifa University Authentication
  slug: khalifa-authentication
  summary_line: none/oauth2/saml/apiKey · 7 schemes
- kind: domain-security
  name: Khalifa University Domain Security
  slug: khalifa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: khalifa
tags:
- University
- Higher Education
- Education
- Research
- Research Data
- Research Repository
- Identity Federation
- OAI-PMH
- Robotics
- United Arab Emirates
- Abu Dhabi
website: https://www.ku.ac.ae
---
