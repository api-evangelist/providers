---
access_model:
  confidence: high
  label: Free · No registration (institution-operated surfaces)
  onboarding: unknown
  pricing: free
  public: true
  source:
  - authentication
  - probe
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: University of Manchester Agentic Access
  operation_count: 4
  slug: university-of-manchester-agentic-access
  summary_line: 4 operations
api_count: 3
apis:
- description: The University's own Shibboleth Identity Provider, entityID https://shib.manchester.ac.uk/shibboleth, asserting the scope manchester.ac.uk. Its entity descriptor is published as signed, machine-readab
  name: Shibboleth SAML Identity Provider (UK Access Management Federation)
  slug: shibboleth-saml-idp
- description: The University's tenancy of Elsevier Pure, its Current Research Information System, reached at pure.manchester.ac.uk and surfaced publicly as Research Explorer at research.manchester.ac.uk. Both hostn
  name: Elsevier Pure CRIS tenancy (REST + OAI-PMH)
  slug: pure-cris-tenancy
- description: The University's institutional research data repository, presented at figshare.manchester.ac.uk, which CNAMEs to figshare.com. Manchester's researchers deposit here and the deposits carry Manchester's
  name: Figshare research data repository tenancy
  slug: figshare-tenancy
- baseURL: https://www.digitalcollections.manchester.ac.uk/iiif
  baseurl_source: declared
  description: IIIF Image API 2.0 level 1 endpoints.
  name: University of Manchester Image API
  slug: university-of-manchester-image-api
- baseURL: https://www.digitalcollections.manchester.ac.uk/iiif
  baseurl_source: declared
  description: IIIF Presentation API 2.1 manifests and collections.
  name: University of Manchester Presentation API
  slug: university-of-manchester-presentation-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The activity API from University of Manchester — 39 operation(s) for activity.
  name: University of Manchester Activity API
  slug: university-of-manchester-activity-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The application API from University of Manchester — 36 operation(s) for application.
  name: University of Manchester Application API
  slug: university-of-manchester-application-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The authorCollaboration API from University of Manchester — 9 operation(s) for authorcollaboration.
  name: University of Manchester Author Collaboration API
  slug: university-of-manchester-authorcollaboration-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The award API from University of Manchester — 37 operation(s) for award.
  name: University of Manchester Award API
  slug: university-of-manchester-award-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The classificationScheme API from University of Manchester — 7 operation(s) for classificationscheme.
  name: University of Manchester Classification Scheme API
  slug: university-of-manchester-classificationscheme-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The concept API from University of Manchester — 4 operation(s) for concept.
  name: University of Manchester Concept API
  slug: university-of-manchester-concept-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The contract API from University of Manchester — 26 operation(s) for contract.
  name: University of Manchester Contract API
  slug: university-of-manchester-contract-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The course API from University of Manchester — 27 operation(s) for course.
  name: University of Manchester Course API
  slug: university-of-manchester-course-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The dataSet API from University of Manchester — 30 operation(s) for dataset.
  name: University of Manchester Data Set API
  slug: university-of-manchester-dataset-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The education API from University of Manchester — 14 operation(s) for education.
  name: University of Manchester Education API
  slug: university-of-manchester-education-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The equipment API from University of Manchester — 28 operation(s) for equipment.
  name: University of Manchester Equipment API
  slug: university-of-manchester-equipment-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The ethicalReview API from University of Manchester — 22 operation(s) for ethicalreview.
  name: University of Manchester Ethical Review API
  slug: university-of-manchester-ethicalreview-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The event API from University of Manchester — 22 operation(s) for event.
  name: University of Manchester Event API
  slug: university-of-manchester-event-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The externalOrganization API from University of Manchester — 29 operation(s) for externalorganization.
  name: University of Manchester External Organization API
  slug: university-of-manchester-externalorganization-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The externalPerson API from University of Manchester — 22 operation(s) for externalperson.
  name: University of Manchester External Person API
  slug: university-of-manchester-externalperson-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The fingerprint API from University of Manchester — 3 operation(s) for fingerprint.
  name: University of Manchester Fingerprint API
  slug: university-of-manchester-fingerprint-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The fundingOpportunity API from University of Manchester — 21 operation(s) for fundingopportunity.
  name: University of Manchester Funding Opportunity API
  slug: university-of-manchester-fundingopportunity-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The impact API from University of Manchester — 31 operation(s) for impact.
  name: University of Manchester Impact API
  slug: university-of-manchester-impact-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The journal API from University of Manchester — 22 operation(s) for journal.
  name: University of Manchester Journal API
  slug: university-of-manchester-journal-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The keywordGroupConfiguration API from University of Manchester — 7 operation(s) for keywordgroupconfiguration.
  name: University of Manchester Keyword Group Configuration API
  slug: university-of-manchester-keywordgroupconfiguration-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The milestone API from University of Manchester — 24 operation(s) for milestone.
  name: University of Manchester Milestone API
  slug: university-of-manchester-milestone-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The organization API from University of Manchester — 34 operation(s) for organization.
  name: University of Manchester Organization API
  slug: university-of-manchester-organization-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The person API from University of Manchester — 58 operation(s) for person.
  name: University of Manchester Person API
  slug: university-of-manchester-person-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The personExpertise API from University of Manchester — 7 operation(s) for personexpertise.
  name: University of Manchester Person Expertise API
  slug: university-of-manchester-personexpertise-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The pressMedia API from University of Manchester — 24 operation(s) for pressmedia.
  name: University of Manchester Press Media API
  slug: university-of-manchester-pressmedia-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The prize API from University of Manchester — 29 operation(s) for prize.
  name: University of Manchester Prize API
  slug: university-of-manchester-prize-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The project API from University of Manchester — 33 operation(s) for project.
  name: University of Manchester Project API
  slug: university-of-manchester-project-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The publisher API from University of Manchester — 18 operation(s) for publisher.
  name: University of Manchester Publisher API
  slug: university-of-manchester-publisher-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The researchOutput API from University of Manchester — 67 operation(s) for researchoutput.
  name: University of Manchester Research Output API
  slug: university-of-manchester-researchoutput-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The role API from University of Manchester — 2 operation(s) for role.
  name: University of Manchester Role API
  slug: university-of-manchester-role-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The semester API from University of Manchester — 8 operation(s) for semester.
  name: University of Manchester Semester API
  slug: university-of-manchester-semester-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The specialization API from University of Manchester — 8 operation(s) for specialization.
  name: University of Manchester Specialization API
  slug: university-of-manchester-specialization-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The studentProject API from University of Manchester — 26 operation(s) for studentproject.
  name: University of Manchester Student Project API
  slug: university-of-manchester-studentproject-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The studentThesis API from University of Manchester — 26 operation(s) for studentthesis.
  name: University of Manchester Student Thesis API
  slug: university-of-manchester-studentthesis-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The thesaurus API from University of Manchester — 5 operation(s) for thesaurus.
  name: University of Manchester Thesaurus API
  slug: university-of-manchester-thesaurus-api
- baseURL: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
  baseurl_source: declared
  description: The user API from University of Manchester — 7 operation(s) for user.
  name: University of Manchester User API
  slug: university-of-manchester-user-api
artifact_total: 54
common:
- group: other
  href: https://artifacts.apis.io/university-of-manchester/capabilities/university-of-manchester-capability-edges.yml
  title: University of Manchester Business Capability Map
  type: CapabilityMap
  url: capabilities/university-of-manchester-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.manchester.ac.uk/
- group: company
  title: ''
  type: Blog
  url: https://www.manchester.ac.uk/rss
- group: operate
  title: ''
  type: Support
  url: https://www.manchester.ac.uk/connect/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.manchester.ac.uk/disclaimer/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.manchester.ac.uk/about/privacy-information/data-protection/
- group: other
  title: ''
  type: Copyright
  url: https://www.manchester.ac.uk/copyright/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/the-university-of-manchester/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/University-of-Manchester
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UoMResearchIT
- group: other
  title: ''
  type: IdentityFederation
  url: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fshib.manchester.ac.uk%2Fshibboleth
- group: build
  title: ''
  type: LibraryCatalog
  url: https://www.library.manchester.ac.uk/
- group: build
  title: ''
  type: DigitalCollections
  url: https://www.digitalcollections.manchester.ac.uk/
- group: other
  title: ''
  type: ResearchRepository
  url: https://research.manchester.ac.uk/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.manchester.ac.uk/study/undergraduate/courses/
- group: other
  title: ''
  type: ResearchComputing
  url: https://research-it.manchester.ac.uk/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.staffnet.manchester.ac.uk/ai-hub/ai-guidelines-and-policies/
- group: build
  title: ''
  type: AITooling
  url: https://www.staffnet.manchester.ac.uk/ai-hub/tools-and-resources/
- group: auth
  href: https://artifacts.apis.io/university-of-manchester/authentication/university-of-manchester-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-manchester-authentication.yml
- group: design
  href: https://artifacts.apis.io/university-of-manchester/conformance/university-of-manchester-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-manchester-conformance.yml
- group: design
  href: https://artifacts.apis.io/university-of-manchester/errors/university-of-manchester-errors.yml
  title: ''
  type: Errors
  url: errors/university-of-manchester-errors.yml
- group: design
  href: https://artifacts.apis.io/university-of-manchester/lifecycle/university-of-manchester-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/university-of-manchester-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/university-of-manchester/rules/university-of-manchester-rules.yml
  title: ''
  type: Rules
  url: rules/university-of-manchester-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-manchester/vocabulary/university-of-manchester-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-manchester-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/university-of-manchester/json-ld/university-of-manchester-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-manchester-context.jsonld
- group: agent
  href: https://artifacts.apis.io/university-of-manchester/agentic-access/university-of-manchester-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/university-of-manchester-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/university-of-manchester/security/university-of-manchester-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-manchester-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-manchester/plans/university-of-manchester-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-manchester-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-manchester/rate-limits/university-of-manchester-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-manchester-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-manchester/finops/university-of-manchester-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-manchester-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-manchester/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-manchester/terms/university-of-manchester-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/university-of-manchester-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/university-of-manchester/privacy/university-of-manchester-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-manchester-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/university-of-manchester/eligibility/university-of-manchester-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/university-of-manchester-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-manchester/data-license/university-of-manchester-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/university-of-manchester-data-license.yml
created: '2026-06-03'
description: 'The University of Manchester is a public research university in Manchester, England, a founding member of the Russell Group and, on the QS World University Rankings, a consistent global top-40 institution. Its programmable footprint is small, real, and almost entirely mis-stated by its own domain names. The University operates exactly three machine-readable surfaces of its own: a IIIF Presentation API and a IIIF Image API serving the John Rylands Library''s digitised manuscripts from the University''s own hosts and its own JANET address space, and a Shibboleth SAML 2.0 Identity Provider registered in the Jisc UK Access Management Federation under entityID https://shib.manchester.ac.uk/shibboleth. Everything else that looks like a Manchester API is a tenancy: pure.manchester.ac.uk and research.manchester.ac.uk both CNAME to uom-aws.elsevierpure.com and serve Elsevier''s Pure product API and OAI-PMH implementation; figshare.manchester.ac.uk CNAMEs to figshare.com. Those are Manchester''s
  records on a supplier''s platform, under a supplier''s contract, and they are recorded here as tenant relationships rather than credited as the University''s engineering. There is no central developer portal, no self-service API keys, no open data portal at data.manchester.ac.uk, and no public course, timetable or SIS API. Thirty-six OpenAPI documents previously held in this repository were Elsevier''s Pure 5.35.2-2 specification split by tag and re-titled; they have been quarantined, not counted.'
examples:
- key_count: 2
  name: University of Manchester Iiif Collection Example
  slug: university-of-manchester-iiif-collection-example
- key_count: 2
  name: University of Manchester Iiif Image Info Example
  slug: university-of-manchester-iiif-image-info-example
- key_count: 2
  name: University of Manchester Iiif Manifest Example
  slug: university-of-manchester-iiif-manifest-example
finops:
- has_sources: true
  method: generated
  name: University of Manchester Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-manchester-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-manchester.png
json_schemas:
- name: University of Manchester IIIF Image API information document
  property_count: 8
  slug: university-of-manchester-iiif-image-info
- name: University of Manchester IIIF Presentation manifest
  property_count: 8
  slug: university-of-manchester-iiif-manifest
jsonld:
- class_count: 15
  name: University Of Manchester Context
  property_count: 14
  slug: university-of-manchester-context
layout: provider
modified: '2026-08-19'
name: University of Manchester
nav: Providers
network: true
overview: 'University of Manchester publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Image API, Presentation API, Activity API, and 38 more. Tagged areas include University, Higher Education, Education, Research, and United Kingdom.


  The University of Manchester catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  University of Manchester''s developer surface includes engineering blog, support, GitHub presence, authentication, and 31 more developer resources.'
plans:
- name: University of Manchester Plans Pricing
  plan_count: 2
  slug: university-of-manchester-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: University of Manchester Rate Limits
  slug: university-of-manchester-rate-limits
rules:
- authorship: derived
  effective_rule_count: 10
  extends: []
  name: University of Manchester API Rules
  rule_count: 10
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 5
  slug: university-of-manchester-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 18.4
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.94
  coverage:
    artifact_dirs: 27
    catalog_earned: 61.3
    catalog_earned_first_party: 0.0
    catalog_gap: 53.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 11.4
    contract_quality: 72.6
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 39.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 5.3
      derived: 0
      marker_coverage: 94.7
      total: 38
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/university-of-manchester/university-of-manchester-2026-06-20T200205.png
security:
- kind: authentication
  name: University of Manchester Authentication
  slug: university-of-manchester-authentication
  summary_line: saml2/none · 2 schemes
- kind: domain-security
  name: University of Manchester Domain Security
  slug: university-of-manchester-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: university-of-manchester
tags:
- University
- Higher Education
- Education
- Research
- United Kingdom
- Russell Group
- Library
- Digital Collections
- IIIF
- Identity Federation
- Research Data
- Research Computing
website: https://www.manchester.ac.uk/
---
