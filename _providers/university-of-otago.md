---
access_model:
  confidence: high
  label: Free · one keyless read surface · repository and LMS APIs gated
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
    openapi_examples: documented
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
  score: 4.3
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: 'The public WordPress REST API (wp-json) of the University of Otago website at artificialintelligence.otago.ac.nz: the route index of the site''s content management system, catalogued as one site surfac'
  name: University of Otago Website (WordPress REST)
  slug: artificialintelligence-otago-ac-nz-website-wordpress-rest
- description: OUR Archive (Otago University Research Archive) is the University's institutional research repository. The DATA, the DOIs and the curation are Otago's; the CONTRACT and the engineering are Ex Libris /
  name: OUR Archive OAI-PMH Metadata — Ex Libris Esploro tenancy
  slug: our-archive-oai
- description: The University's learning management system runs on Anthology Blackboard Learn at blackboard.otago.ac.nz, which CNAMEs to otago.blackboard.com and on to AWS ap-southeast-2. The tenancy, roster and cou
  name: Blackboard Learn — University of Otago tenancy
  slug: blackboard-learn
- description: Otago's SAML 2.0 identity is published as a complete IDPSSODescriptor in the SIGNED Tuakiri NZ Access Federation metadata aggregate, under entityID https://idp.otago.ac.nz/idp/shibboleth with DisplayN
  name: University of Otago Identity Provider (SAML 2.0 / Shibboleth) — Tuakiri Hosted Login
  slug: tuakiri-idp
- description: Otago's persistent-identifier registrations, readable through each registry's public REST API. Confirmed live 2026-08-30. DataCite carries provider `otagouni` — "University of Otago", memberType conso
  name: Otago Scholarly Identifier Registrations (DataCite + Crossref)
  slug: scholarly-identifiers
artifact_total: 13
common:
- group: company
  title: ''
  type: Website
  url: https://www.otago.ac.nz/
- group: other
  title: ''
  type: ResearchRepository
  url: https://ourarchive.otago.ac.nz/
- group: other
  title: ''
  type: IdentityFederation
  url: https://directory.tuakiri.ac.nz/metadata/tuakiri-metadata-signed.xml
- group: other
  title: ''
  type: IdentityFederation
  url: https://docs.tuakiri.ac.nz/
- group: docs
  title: ''
  type: APIReference
  url: https://artificialintelligence.otago.ac.nz/wp-json/
- group: other
  title: ''
  type: AIPolicy
  url: https://artificialintelligence.otago.ac.nz/
- group: other
  title: ''
  type: AIPolicy
  url: https://otago.libguides.com/Generative_AI/policies
- group: other
  title: ''
  type: AIPolicy
  url: https://ask.otago.ac.nz/knowledgebase/article/KA-10005970/en-us
- group: operate
  title: ''
  type: Support
  url: https://ask.otago.ac.nz/
- group: auth
  title: ''
  type: Authentication
  url: https://ask.otago.ac.nz/knowledgebase/article/KA-10002700/en-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-otago/
- group: design
  href: https://artifacts.apis.io/university-of-otago/conformance/university-of-otago-education-standards.yml
  title: ''
  type: Conformance
  url: conformance/university-of-otago-education-standards.yml
- group: auth
  href: https://artifacts.apis.io/university-of-otago/authentication/university-of-otago-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-otago-authentication.yml
- group: design
  href: https://artifacts.apis.io/university-of-otago/vocabulary/university-of-otago-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-otago-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/university-of-otago/examples/university-of-otago-examples.yml
  title: ''
  type: Examples
  url: examples/university-of-otago-examples.yml
- group: auth
  href: https://artifacts.apis.io/university-of-otago/security/university-of-otago-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-otago-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-otago/plans/university-of-otago-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-otago-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-otago/rate-limits/university-of-otago-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-otago-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-otago/finops/university-of-otago-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-otago-finops.yml
- group: design
  href: https://artifacts.apis.io/university-of-otago/json-ld/university-of-otago-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-otago-context.jsonld
- group: company
  href: https://artifacts.apis.io/university-of-otago/blogs/blogs.json
  title: ''
  type: Blog
  url: blogs/blogs.json
- group: other
  href: https://artifacts.apis.io/university-of-otago/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'The University of Otago — Te Whare Wānanga o Ōtākou — is New Zealand''s oldest university, founded in 1869 in Dunedin and registered as https://ror.org/01jmxt844. It operates no public developer program: there is no developer portal, no API reference, no open-data portal and no OpenAPI published under any otago.ac.nz path found in this run. Exactly ONE machine-readable surface is both on Otago''s own domain and operated by Otago — the self-hosted WordPress REST API behind its AI guidance site at artificialintelligence.otago.ac.nz, which serves a 144-route discovery document and published content keyless. Everything else that carries an Otago name is a vendor contract running under it: OUR Archive at ourarchive.otago.ac.nz is an Ex Libris / Clarivate Esploro tenancy (the hostname is Otago''s, the CNAME goes to ap02.esploro.exlibrisgroup.com) whose OAI-PMH endpoint is deployed but refuses public harvesting with error_code 21; blackboard.otago.ac.nz is an Anthology Blackboard
  Learn tenancy running release 4000.21.0 whose REST API answers 401 to everything but a version check; and Otago''s SAML 2.0 identity is published in the signed Tuakiri NZ Access Federation metadata under entityID https://idp.otago.ac.nz/idp/shibboleth while every one of its SSO bindings actually resolves to REANNZ''s Tuakiri Hosted Login service. Otago''s scholarly identifier registrations are real and institution-attributed — DataCite provider otagouni with 334 DOIs in OUR Archive, and Crossref member 4843 "University of Otago Library" holding prefix 10.11157 with 2,537 DOIs. This profile is deliberately thin because the footprint is thin, and the surfaces that exist are recorded under the operator that actually runs them.'
examples:
- key_count: 1
  name: University of Otago Blackboard Version Response
  slug: university-of-otago-blackboard-version-response
- key_count: 14
  name: University of Otago Wp Rest Root Response
  slug: university-of-otago-wp-rest-root-response
finops:
- has_sources: true
  method: generated
  name: University of Otago Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-otago-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-otago.png
jsonld:
- class_count: 8
  name: University Of Otago Context
  property_count: 3
  slug: university-of-otago-context
layout: provider
modified: '2026-08-30'
name: University of Otago
nav: Providers
network: true
overview: 'University of Otago is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include University, Higher Education, Education, New Zealand, and Research.


  The University of Otago catalog on APIs.io includes 1 JSON-LD context.


  University of Otago''s developer surface includes API reference, support, authentication, code examples, engineering blog, and 17 more developer resources.'
plans:
- name: University of Otago Plans Pricing
  plan_count: 2
  slug: university-of-otago-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: University of Otago Rate Limits
  slug: university-of-otago-rate-limits
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 18.4
      score: 12.4
      weight: 0.15
    base: 20.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.5
  coverage:
    artifact_dirs: 14
    catalog_earned: 48.3
    catalog_earned_first_party: 0.0
    catalog_gap: 66.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 3.8
    contract_quality: 20.9
    developer_ergonomics: 34.9
    discoverability: 62.5
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 19.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/university-of-otago/university-of-otago-2026-06-20T200216.png
security:
- kind: authentication
  name: University of Otago Authentication
  slug: university-of-otago-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: University of Otago Domain Security
  slug: university-of-otago-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: university-of-otago
tags:
- University
- Higher Education
- Education
- New Zealand
- Research
- Research Repository
- Open Access
- Repository
- Identity Federation
- Shibboleth
- SAML
- OAI-PMH
- LMS
- DataCite
- Crossref
- Metadata
- Library
website: https://www.otago.ac.nz/
---
