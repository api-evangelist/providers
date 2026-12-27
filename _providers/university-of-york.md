---
access_model:
  confidence: high
  label: Free · keyless, no registration, CORS open
  onboarding: open
  pricing: free
  public: true
  source:
  - authentication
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 28.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The University's own SAML 2.0 identity provider at shib.york.ac.uk, running Shibboleth. It is the authentication surface through which every bought platform — Pure, Primo, the VLE — is actually reache
  name: University of York Shibboleth Identity Provider
  slug: shibboleth-idp
- description: The Elsevier Pure REST Web Service running on the University of York's tenant host. The documentation index answers without a key and the versioned API serves a 1.1 MB OpenAPI document, but the API it
  name: Elsevier Pure Web Services (University of York tenant)
  slug: pure-web-services
- description: YorSearch is the University of York library discovery service, an Ex Libris Primo front end over an Alma backend (view id 44YORK_INST:NUI). The discovery UI is live on a York host, but programmatic ac
  name: YorSearch Library Discovery (Ex Libris Primo / Alma)
  slug: yorsearch-primo
- description: White Rose Research Online is the shared EPrints institutional repository of the Universities of York, Leeds and Sheffield, on the consortium's own whiterose.ac.uk domain. Its OAI-PMH 2.0 interface is
  name: White Rose Research Online OAI-PMH (consortium)
  slug: wrro-oai
- description: White Rose eTheses Online is the shared EPrints theses repository of York, Leeds and Sheffield, running on the consortium's own domain. Its OAI-PMH 2.0 interface Identifies as "White Rose eTheses Onli
  name: White Rose eTheses Online OAI-PMH (consortium)
  slug: wreo-oai
- baseURL: https://discover.york.ac.uk
  baseurl_source: declared
  description: IIIF Image API 3.0, compliance level 2.
  name: University of York IIIF Image API
  slug: university-of-york-iiif-image-api
- baseURL: https://discover.york.ac.uk
  baseurl_source: declared
  description: IIIF Presentation API 3.0 manifests and canvases.
  name: University of York IIIF Presentation API
  slug: university-of-york-iiif-presentation-api
- baseURL: https://pure.york.ac.uk/ws/oai
  baseurl_source: declared
  description: Open Archives Initiative Protocol for Metadata Harvesting 2.0.
  name: University of York OAI PMH API
  slug: university-of-york-oai-pmh-api
- baseURL: https://discover.york.ac.uk
  baseurl_source: declared
  conformant_ops: 1
  description: Full-text and faceted search over the digital collections index.
  name: University of York Search API
  slug: university-of-york-search-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/university-of-york/capabilities/university-of-york-capability-edges.yml
  title: University of York Business Capability Map
  type: CapabilityMap
  url: capabilities/university-of-york-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.york.ac.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://discover.york.ac.uk/about/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/university-of-york
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/school/uniofyork/
- group: operate
  title: ''
  type: Status
  url: https://status.york.ac.uk/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.york.ac.uk/about/legal-statements/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.york.ac.uk/about/legal-statements/#privacy
- group: operate
  title: ''
  type: Support
  url: https://www.york.ac.uk/it-services/
- group: company
  title: ''
  type: Blog
  url: https://www.york.ac.uk/news-and-events/
- group: other
  title: ''
  type: OpenData
  url: https://discover.york.ac.uk/
- group: other
  title: ''
  type: ResearchRepository
  url: https://pure.york.ac.uk/portal/
- group: other
  title: ''
  type: ResearchRepository
  url: https://eprints.whiterose.ac.uk/
- group: other
  title: ''
  type: ResearchRepository
  url: https://etheses.whiterose.ac.uk/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://yorsearch.york.ac.uk/discovery/search?vid=44YORK_INST:NUI
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.york.ac.uk/study/undergraduate/courses/
- group: other
  title: ''
  type: ResearchComputing
  url: https://vikingdocs.york.ac.uk/
- group: other
  title: ''
  type: ResearchComputing
  url: https://www.york.ac.uk/it-services/tools/viking/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.york.ac.uk/about/ai/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.york.ac.uk/students/studying/assessment-and-examination/ai/taught-student-guidance/
- group: build
  title: ''
  type: AITooling
  url: https://www.york.ac.uk/it-services/tools/generative-ai-tools/
- group: auth
  href: https://artifacts.apis.io/university-of-york/security/university-of-york-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-york-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-york/plans/university-of-york-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-york-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-york/rate-limits/university-of-york-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-york-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-york/finops/university-of-york-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-york-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-york/review.yml
  title: ''
  type: Review
  url: review.yml
- group: design
  href: https://artifacts.apis.io/university-of-york/conformance/university-of-york-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-york-conformance.yml
- group: auth
  href: https://artifacts.apis.io/university-of-york/authentication/university-of-york-authentication.yml
  title: ''
  type: x-authentication
  url: authentication/university-of-york-authentication.yml
- group: design
  href: https://artifacts.apis.io/university-of-york/errors/university-of-york-errors.yml
  title: ''
  type: x-errors
  url: errors/university-of-york-errors.yml
- group: design
  href: https://artifacts.apis.io/university-of-york/lifecycle/university-of-york-lifecycle.yml
  title: ''
  type: x-lifecycle
  url: lifecycle/university-of-york-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/university-of-york/vocabulary/university-of-york-vocabulary.yml
  title: ''
  type: x-vocabulary
  url: vocabulary/university-of-york-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/university-of-york/rules/university-of-york-rules.yml
  title: ''
  type: x-rules
  url: rules/university-of-york-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-york/rules/university-of-york-jsonschema-spectral-rules.yml
  title: ''
  type: x-rules
  url: rules/university-of-york-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-york/json-ld/university-of-york-context.jsonld
  title: ''
  type: x-json-ld
  url: json-ld/university-of-york-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/university-of-york/terms/university-of-york-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/university-of-york-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/university-of-york/privacy/university-of-york-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-york-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-york/data-license/university-of-york-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/university-of-york-data-license.yml
created: '2026-06-03'
description: 'The University of York is a public research university in York, United Kingdom, and a member of the Russell Group. It operates no central developer portal, no API gateway, no self-service key issuance and no documented course, timetable or student-information API — and this profile says so rather than padding it. What it does operate, found by probing rather than by reading claims, is a genuinely first-party machine-readable estate around its digitised collections: a keyless JSON search API over 415,165 archive, library and cultural-heritage records at discover.york.ac.uk, a IIIF Image API 3.0 deployment at compliance level 2, IIIF Presentation API 3.0 manifests and canvases, all under the University''s own ARK namespace (NAAN 36941); plus a live OAI-PMH 2.0 harvesting endpoint on its own research-portal host that emits ORCID iDs in its MODS records, and a Shibboleth SAML 2.0 identity provider. Everything else that looks like a York API is someone else''s contract running under
  York''s name: the Elsevier Pure REST Web Service, Ex Libris Primo/Alma discovery (YorSearch), and the White Rose Research Online and White Rose eTheses Online EPrints repositories shared with Leeds and Sheffield. Those are recorded here as tenant relationships, which they are, and not as York engineering, which they are not.'
examples:
- key_count: 7
  name: University of York Digital Collections Search Example
  slug: university-of-york-digital-collections-search-example
- key_count: 7
  name: University of York Iiif Image Info Example
  slug: university-of-york-iiif-image-info-example
- key_count: 7
  name: University of York Iiif Presentation Manifest Example
  slug: university-of-york-iiif-presentation-manifest-example
finops:
- has_sources: true
  method: generated
  name: University of York Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-york-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-york.png
json_schemas:
- name: University of York Digital Collections Item
  property_count: 48
  slug: university-of-york-digital-collections-item
- name: University of York IIIF Image API 3.0 Information Document
  property_count: 12
  slug: university-of-york-iiif-image-info
jsonld:
- class_count: 18
  name: University Of York Context
  property_count: 14
  slug: university-of-york-context
layout: provider
modified: '2026-08-30'
name: University of York
nav: Providers
network: true
overview: 'University of York publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including IIIF Image API, IIIF Presentation API, OAI PMH API, and 6 more. Tagged areas include University, Higher Education, Education, United Kingdom, and Russell Group.


  The University of York catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  University of York''s developer surface includes documentation, status page, support, engineering blog, and 33 more developer resources.'
plans:
- name: University of York Plans Pricing
  plan_count: 2
  slug: university-of-york-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: University of York Rate Limits
  slug: university-of-york-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: University of York — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: university-of-york-jsonschema-spectral-rules
- authorship: derived
  effective_rule_count: 14
  extends: []
  name: University of York API Rules
  rule_count: 14
  severity_counts:
    error: 9
    hint: 0
    info: 0
    warn: 5
  slug: university-of-york-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 18.4
      score: 15.4
      weight: 0.15
    base: 38.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.0
  coverage:
    artifact_dirs: 25
    catalog_earned: 58.3
    catalog_earned_first_party: 0.0
    catalog_gap: 56.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 9.8
    contract_quality: 69.6
    developer_ergonomics: 25.6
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
  previous_composite: 38.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/university-of-york/university-of-york-2026-06-20T200333.png
security:
- kind: authentication
  name: University of York Authentication
  slug: university-of-york-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: University of York Domain Security
  slug: university-of-york-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: university-of-york
tags:
- University
- Higher Education
- Education
- United Kingdom
- Russell Group
- Digital Collections
- Cultural Heritage
- Archives
- IIIF
- Research Data
- Open Access
- OAI-PMH
- Identity Federation
- Library
- Research Computing
website: https://www.york.ac.uk/
---
