---
access_model:
  confidence: high
  label: Free · partially public, no registration offered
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
api_count: 1
apis:
- description: Boston University's SAML 2.0 identity provider, publishing machine-readable entity metadata at its own host. The EntityDescriptor carries entityID https://shib.bu.edu/idp/shibboleth, the Shibboleth sc
  name: Boston University Shibboleth Identity Provider
  slug: shibboleth-identity-federation
- description: OpenBU is Boston University Libraries' open-access institutional repository. The content, the collections and the 2144 Handle prefix are Boston University's; the software is DSpace 7.6 and the deploym
  name: OpenBU Repository — OAI-PMH and DSpace REST (Atmire-operated)
  slug: openbu-oai
- description: Boston University Libraries' discovery layer runs on Ex Libris Primo under Boston University's tenant view 01BOSU_INST:BULS. The catalogue data is the library's; the discovery API surface belongs to E
  name: BU Libraries Discovery (Ex Libris Primo)
  slug: primo-discovery
- description: Boston University's learning management system is Blackboard Learn, running on the vendor's infrastructure behind a bu.edu hostname. The Learn public REST API responds at /learn/api/public/v1/ — the u
  name: Blackboard Learn REST API (BU tenant)
  slug: blackboard-learn
- description: Boston University IS&T brokers Large Language Model API keys to affiliated faculty, researchers, staff and departments, reselling access to Microsoft Azure OpenAI and Amazon Bedrock (including Anthrop
  name: AI API Access (Azure OpenAI / Amazon Bedrock)
  slug: ai-api-access
- description: 'The public WordPress REST API (wp-json) of the Boston University website at www.bu.edu: the route index of the site''s content management system, catalogued as one site surface rather than as separate '
  name: Boston University Website (WordPress REST)
  slug: bu-edu-website-wordpress-rest
artifact_total: 13
common:
- group: company
  title: ''
  type: Website
  url: https://www.bu.edu/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bu.edu/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bu-ist
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/bu-rcs
- group: other
  title: ''
  type: IdentityFederation
  url: https://shib.bu.edu/idp/shibboleth
- group: other
  title: ''
  type: ResearchRepository
  url: https://open.bu.edu/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://bu.primo.exlibrisgroup.com/discovery/search?vid=01BOSU_INST:BULS
- group: other
  title: ''
  type: ResearchComputing
  url: https://www.bu.edu/tech/support/research/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.bu.edu/aida/ai-education/ai-at-work/generative-ai-guidelines-for-bu-faculty-staff/
- group: build
  title: ''
  type: AITooling
  url: https://www.bu.edu/aida/
- group: operate
  title: ''
  type: Support
  url: https://www.bu.edu/tech/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bu.edu/policies/conditions-of-use-policy-computing-ethics/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bu.edu/policies/digital-privacy-statement/
- group: company
  title: ''
  type: Blog
  url: https://www.bu.edu/today/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.bu.edu/today/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/boston-university/
- group: design
  href: https://artifacts.apis.io/boston/conformance/boston-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boston-conformance.yml
- group: auth
  href: https://artifacts.apis.io/boston/authentication/boston-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boston-authentication.yml
- group: design
  href: https://artifacts.apis.io/boston/errors/boston-errors.yml
  title: ''
  type: Errors
  url: errors/boston-errors.yml
- group: design
  href: https://artifacts.apis.io/boston/lifecycle/boston-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/boston-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/boston/vocabulary/boston-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/boston-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/boston/json-ld/boston-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/boston-context.jsonld
- group: auth
  href: https://artifacts.apis.io/boston/security/boston-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boston-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/boston/plans/boston-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boston-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/boston/rate-limits/boston-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/boston-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/boston/finops/boston-finops.yml
  title: ''
  type: FinOps
  url: finops/boston-finops.yml
- group: other
  href: https://artifacts.apis.io/boston/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/boston/privacy/boston-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boston-privacy-policy.yml
created: '2026-06-03'
description: 'Boston University is a private research university in Boston, Massachusetts, chartered in 1869, serving roughly 37,000 students across three campuses. Like most universities it is a federation of buyers rather than an API producer, and its programmable footprint has to be read that way. The one substantial machine-readable interface Boston University both operates AND authors is the WordPress REST API on www.bu.edu: nine of its fifteen namespaces are BU IS&T''s own plugins — bu-alert, bu-blocks, bu-navigation, bu-slideshow, bu-tts and others — open-sourced at github.com/bu-ist and documented at developer.bu.edu, with some routes public and some returning 401. Alongside it, Boston University operates a Shibboleth SAML 2.0 identity provider at shib.bu.edu whose entity metadata is public, registered by InCommon and exported to eduGAIN with the REFEDS Research & Scholarship and SIRTFI entity categories. Everything else that looks like a Boston University API is a vendor''s contract
  running under BU''s name: OpenBU is a DSpace 7.6 instance operated by Atmire (open.bu.edu CNAMEs to boston-prod.cname.atmire.com and its OAI-PMH Identify returns the vendor''s admin email), the library discovery layer is Ex Libris Primo, and the LMS is Blackboard Learn. Those are recorded here as tenant relationships, not as Boston University engineering. There is no central developer portal, no API key programme, no published API changelog, and the internal WEB APIs portal at webapi.bu.edu is NXDOMAIN.'
finops:
- has_sources: true
  method: generated
  name: Boston University Finops
  primary_unit: ''
  service_category: Education
  slug: boston-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/boston.png
json_schemas:
- name: Boston University WordPress REST API schemas
  property_count: 0
  slug: boston-wordpress-schemas
jsonld:
- class_count: 25
  name: Boston Context
  property_count: 5
  slug: boston-context
layout: provider
modified: '2026-08-30'
name: Boston University
nav: Providers
network: true
overview: 'Boston University publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs. Tagged areas include University, Higher Education, Education, United States, and Massachusetts.


  The Boston University catalog on APIs.io includes 1 JSON-LD context.


  Boston University''s developer surface includes documentation, support, engineering blog, authentication, and 24 more developer resources.'
plans:
- name: Boston University Plans Pricing
  plan_count: 2
  slug: boston-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Boston University Rate Limits
  slug: boston-rate-limits
score:
  band: emerging
  composite: 21.1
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
    base: 21.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.06
  coverage:
    artifact_dirs: 21
    catalog_earned: 40.3
    catalog_earned_first_party: 0.0
    catalog_gap: 74.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 3.8
    contract_quality: 16.8
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.1
  provenance:
    conformance: first-party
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
screenshot: https://apis.io/screenshots/boston/boston-2026-06-20T173612.png
security:
- kind: authentication
  name: Boston University Authentication
  slug: boston-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Boston University Domain Security
  slug: boston-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: boston
tags:
- University
- Higher Education
- Education
- United States
- Massachusetts
- Private Research University
- Research
- Research Data
- Library
- Identity Federation
- Content Management
- Open Access
website: https://www.bu.edu/
---
