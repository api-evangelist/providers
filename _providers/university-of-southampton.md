---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The University's own Shibboleth 3.x Identity Provider, entityID https://webauth.soton.ac.uk/shibboleth, asserting shibmd:Scope soton.ac.uk. Its entity descriptor is published both by the IdP itself an
  name: Shibboleth SAML Identity Provider (UK Access Management Federation)
  slug: shibboleth-saml-idp
- description: 'The University''s tenancy of Elsevier Pure, its Current Research Information System, at pure.soton.ac.uk. Pure is now the system of record: researchers deposit into Pure and outputs flow onward to ePri'
  name: Elsevier Pure CRIS tenancy
  slug: pure-cris-tenancy
- description: The University's tenancy of Figshare for research data, at southampton.figshare.com. Live and reachable but fronted by an AWS WAF bot challenge — HTTP 202 with header x-amzn-waf-action:challenge and a
  name: Figshare research data repository tenancy
  slug: figshare-tenancy
- baseURL: https://data.southampton.ac.uk/
  baseurl_source: declared
  description: DCAT catalogue of the datasets the service publishes.
  name: University of Southampton Catalogue API
  slug: university-of-southampton-catalogue-api
- baseURL: https://eprints.soton.ac.uk/rest
  baseurl_source: contract
  description: Enumeration of the repository's exposed datasets.
  name: University of Southampton Datasets API
  slug: university-of-southampton-datasets-api
- baseURL: https://eprints.soton.ac.uk/rest
  baseurl_source: contract
  description: Individual repository records.
  name: University of Southampton Eprints API
  slug: university-of-southampton-eprints-api
- baseURL: https://eprints.soton.ac.uk/cgi/oai2
  baseurl_source: declared
  description: Open Archives Initiative Protocol for Metadata Harvesting, version 2.0.
  name: University of Southampton OAI PMH API
  slug: university-of-southampton-oai-pmh-api
- baseURL: https://data.southampton.ac.uk/
  baseurl_source: declared
  description: Dereferenceable resource URIs for campus concepts.
  name: University of Southampton Resources API
  slug: university-of-southampton-resources-api
artifact_total: 15
common:
- group: company
  title: ''
  type: Website
  url: https://www.southampton.ac.uk/
- group: other
  title: ''
  type: OpenData
  url: https://data.southampton.ac.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://www.data.southampton.ac.uk/faq.html
- group: other
  title: ''
  type: ResearchRepository
  url: https://eprints.soton.ac.uk/
- group: other
  title: ''
  type: IdentityFederation
  url: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fwebauth.soton.ac.uk%2Fshibboleth
- group: other
  title: ''
  type: AIPolicy
  url: https://www.southampton.ac.uk/about/governance/regulations-policies/policies/using-gen-ai-during-your-studies
- group: build
  title: ''
  type: AITooling
  url: https://ai.southampton.ac.uk/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/southampton
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/southampton
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-southampton/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.southampton.ac.uk/about/governance/regulations-policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.southampton.ac.uk/about/governance/information-publications/publication-scheme
- group: operate
  title: ''
  type: Support
  url: https://www.southampton.ac.uk/isolutions/
- group: company
  title: ''
  type: Blog
  url: https://blog.soton.ac.uk/data/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.soton.ac.uk/data/feed/
- group: auth
  href: https://artifacts.apis.io/university-of-southampton/security/university-of-southampton-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-southampton-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-southampton/plans/university-of-southampton-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-southampton-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-southampton/rate-limits/university-of-southampton-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-southampton-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-southampton/finops/university-of-southampton-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-southampton-finops.yml
- group: auth
  href: https://artifacts.apis.io/university-of-southampton/authentication/university-of-southampton-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-southampton-authentication.yml
- group: design
  href: https://artifacts.apis.io/university-of-southampton/conformance/university-of-southampton-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-southampton-conformance.yml
- group: design
  href: https://artifacts.apis.io/university-of-southampton/vocabulary/university-of-southampton-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-southampton-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/university-of-southampton/rules/university-of-southampton-rules.yml
  title: ''
  type: Rules
  url: rules/university-of-southampton-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-southampton/errors/university-of-southampton-errors.yml
  title: ''
  type: Errors
  url: errors/university-of-southampton-errors.yml
- group: design
  href: https://artifacts.apis.io/university-of-southampton/lifecycle/university-of-southampton-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/university-of-southampton-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/university-of-southampton/scopes/university-of-southampton-scopes.yml
  title: ''
  type: Scopes
  url: scopes/university-of-southampton-scopes.yml
- group: other
  href: https://artifacts.apis.io/university-of-southampton/review.yml
  title: ''
  type: Review
  url: review.yml
- group: company
  href: https://artifacts.apis.io/university-of-southampton/blogs/blogs.json
  title: ''
  type: x-blogs
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/university-of-southampton/json-ld/university-of-southampton-context.jsonld
  title: ''
  type: x-json-ld
  url: json-ld/university-of-southampton-context.jsonld
- group: other
  href: https://artifacts.apis.io/university-of-southampton/privacy/university-of-southampton-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-southampton-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/university-of-southampton/ai-preferences/university-of-southampton-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/university-of-southampton-ai-preferences.yml
created: '2026-06-03'
description: 'The University of Southampton is a public research university in Southampton, United Kingdom, a founding member of the Russell Group and one of the few institutions in this cohort whose programmable footprint is genuinely its own engineering rather than a supplier''s contract running under its name. Four institution-operated surfaces were found and verified by live probe on 2026-08-30. The University of Southampton Open Data Service at data.southampton.ac.uk, with persistent identifiers under id.southampton.ac.uk, publishes twenty-two datasets of campus, building, organisational, catalogue, transport and facilities data as five-star linked data under the Open Government Licence, reachable by content negotiation in Turtle, RDF/XML and N-Triples and by bulk dump per dataset. It is institution-built on tooling Southampton wrote, and it covers the campus-life and timetable classes that universities operate and almost never publish. The University runs its own Shibboleth 3.x SAML
  2.0 Identity Provider, entityID https://webauth.soton.ac.uk/shibboleth, scope soton.ac.uk, registered in the Jisc UK Access Management Federation and reachable through eduGAIN. ePrints Soton, the institutional research repository, exposes a live open OAI-PMH 2.0 interface offering eight metadata formats including RIOXX v2.0, plus a read REST interface over the EPrints data model; the platform is EPrints 3.3.15, software developed at Southampton itself, so uniquely in this cohort neither the host nor the repository software belongs to a vendor. The University is a DataCite member in its own right with 6,735 DOIs minted under its own prefix 10.5258, and a Crossref member under prefix 10.22493. Two further surfaces are real but tenant-operated and are recorded as relationships without holding the supplier''s specification: the Elsevier Pure CRIS tenancy at pure.soton.ac.uk, which is now the system of record for research deposit and whose public web services are switched off, and the Figshare
  research data tenancy at southampton.figshare.com. One prominent claim in the previous profile of this institution is now false and has been withdrawn. The public SPARQL endpoint at sparql.data.southampton.ac.uk is decommissioned: it answers every request with HTTP 200 and the body "Sorry, We no longer off a public SPARQL interface to Southampton Open Data", and the Open Data catalogue''s own VoID metadata still advertises it. There is no central developer portal, no api.southampton.ac.uk and no public course, registrar or research-computing API. Access across the estate is open and standards-based rather than key-gated, and no surface publishes a version, changelog, status page or deprecation signal.'
finops:
- has_sources: true
  method: derived
  name: University of Southampton Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-southampton-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-southampton.png
jsonld:
- class_count: 6
  name: University Of Southampton Context
  property_count: 8
  slug: university-of-southampton-context
layout: provider
modified: '2026-08-30'
name: University of Southampton
nav: Providers
network: true
overview: 'University of Southampton publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Catalogue API, Datasets API, Eprints API, and 5 more. Tagged areas include University, Higher Education, Education, Russell Group, and United Kingdom.


  The University of Southampton catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  University of Southampton''s developer surface includes documentation, support, engineering blog, authentication, and 27 more developer resources.'
plans:
- name: University of Southampton Plans Pricing
  plan_count: 3
  slug: university-of-southampton-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 4
  name: University of Southampton Rate Limits
  slug: university-of-southampton-rate-limits
rules:
- authorship: derived
  effective_rule_count: 0
  extends: []
  name: University of Southampton API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: university-of-southampton-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 18.4
      score: 19.8
      weight: 0.15
    base: 32.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.15
  coverage:
    artifact_dirs: 23
    catalog_earned: 73.3
    catalog_earned_first_party: 24.0
    catalog_gap: 41.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 3.8
    contract_quality: 22.6
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/university-of-southampton/university-of-southampton-2026-06-20T200226.png
security:
- kind: authentication
  name: University of Southampton Authentication
  slug: university-of-southampton-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: University of Southampton Domain Security
  slug: university-of-southampton-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: university-of-southampton
tags:
- University
- Higher Education
- Education
- Russell Group
- United Kingdom
- Open Data
- Linked Data
- Research Repository
- Identity Federation
- OAI-PMH
- Research
- Course Catalog
website: https://www.southampton.ac.uk/
---
