---
access_model:
  confidence: high
  label: Free · anonymous, no registration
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
- description: 'Public, anonymous, read-only GraphQL API for jMorp — the Japanese Multi Omics Reference Panel published by the Tohoku Medical Megabank Organization (ToMMo), an institute of Tohoku University. Runs on '
  name: jMorp GraphQL API (Tohoku Medical Megabank Organization)
  slug: jmorp-graphql
- description: OAI-PMH 2.0 metadata harvesting endpoint for TOUR (TOhoku University Repository). The collection, the departmental set hierarchy and the administrative contact (syskan@grp.tohoku.ac.jp) are Tohoku Uni
  name: TOUR Institutional Repository OAI-PMH
  slug: tour-oai-pmh
- description: Tohoku University's own SAML 2.0 Identity Provider, registered in GakuNin — the Japanese academic access-management federation operated by NII. entityID https://idp.auth.tohoku.ac.jp/idp/shibboleth, O
  name: GakuNin Shibboleth Identity Provider
  slug: gakunin-shibboleth-idp
- description: Three Tohoku University units are Crossref members registering DOIs under their own prefixes, verified against api.crossref.org on 2026-09-01 — member 622 Tohoku University Medical Press (10.1620, 11,
  name: Crossref DOI Registration Membership
  slug: crossref-membership
- description: Tohoku University's Research Organization Registry record, ROR ID 01dq60k83, carrying the English, romanized and Japanese names and the canonical institutional URL. The identifier that makes the Cross
  name: ROR Organization Record
  slug: ror-registration
artifact_total: 15
common:
- group: company
  title: ''
  type: Website
  url: https://www.tohoku.ac.jp/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cl-tohoku
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/tohoku-univ/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tohoku.ac.jp/en/misc/privacy_policy.html
- group: operate
  title: ''
  type: Support
  url: https://www.tohoku.ac.jp/en/misc/contact.html
- group: company
  title: ''
  type: Blog
  url: https://www.tohoku.ac.jp/en/news/
- group: docs
  title: ''
  type: Documentation
  url: https://www.library.tohoku.ac.jp/support/openaccess/
- group: other
  title: ''
  type: ResearchRepository
  url: https://tohoku.repo.nii.ac.jp/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://opac.library.tohoku.ac.jp/opac/opac_search/?lang=1&smode=1
- group: learn
  title: ''
  type: CourseCatalog
  url: https://qsl.cds.tohoku.ac.jp/qsl/
- group: other
  title: ''
  type: IdentityFederation
  url: https://metadata.gakunin.nii.ac.jp/gakunin-metadata.xml
- group: other
  title: ''
  type: ResearchComputing
  url: https://www.cc.tohoku.ac.jp/en/
- group: other
  title: ''
  type: AIPolicy
  url: https://olg.cds.tohoku.ac.jp/forstaff/ai-tools
- group: other
  title: ''
  type: OpenData
  url: https://jmorp.megabank.tohoku.ac.jp/
- group: design
  href: https://artifacts.apis.io/tohoku/json-ld/tohoku-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tohoku-context.jsonld
- group: design
  href: https://artifacts.apis.io/tohoku/conformance/tohoku-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tohoku-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tohoku/security/tohoku-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tohoku-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tohoku/plans/tohoku-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tohoku-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tohoku/rate-limits/tohoku-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tohoku-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tohoku/finops/tohoku-finops.yml
  title: ''
  type: FinOps
  url: finops/tohoku-finops.yml
- group: other
  href: https://artifacts.apis.io/tohoku/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/tohoku/data-license/tohoku-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tohoku-data-license.yml
created: '2026-06-03'
description: 'Tohoku University is a Japanese national research university in Sendai, founded in 1907, one of the seven former Imperial Universities and a Designated National University. Its programmable footprint is small, unevenly distributed, and mostly NOT operated by central IT — which is the honest shape for a university, and the profile says so rather than padding it. Exactly one unambiguously institution-operated API was found: jMorp, the Japanese Multi Omics Reference Panel published by the Tohoku Medical Megabank Organization at jmorp.megabank.tohoku.ac.jp, which answers anonymous GraphQL queries and full schema introspection over a 305-field read-only query root. Everything else is a relationship rather than a contract: the TOUR institutional repository is a tenant on NII''s JAIRO Cloud (WEKO3) with a live OAI-PMH 2.0 endpoint; the university operates its own SAML 2.0 Shibboleth Identity Provider registered in the GakuNin national academic federation; and three of its units are
  Crossref DOI-registering members. There is no central developer portal, no API key issuance, no open-data platform, no llms.txt, no MCP server and no published OpenAPI anywhere on tohoku.ac.jp. Public course information is served as HTML by the university''s own QuickSyllabus, not as an API.'
examples:
- key_count: 7
  name: Tohoku University Jmorp Datasets Example
  slug: tohoku-jmorp-datasets-example
- key_count: 7
  name: Tohoku University Jmorp Gene Lookup Example
  slug: tohoku-jmorp-gene-lookup-example
- key_count: 7
  name: Tohoku University Tour Oai Pmh Identify Example
  slug: tohoku-tour-oai-pmh-identify-example
finops:
- has_sources: true
  method: generated
  name: Tohoku University Finops
  primary_unit: ''
  service_category: Education
  slug: tohoku-finops
  template: false
graphqls:
- description: 'generated: 2026-09-01'
  name: jMorp GraphQL API — Tohoku University (ToMMo)
  slug: tohoku-jmorp-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tohoku.png
jsonld:
- class_count: 28
  name: Tohoku Context
  property_count: 6
  slug: tohoku-context
layout: provider
modified: '2026-09-01'
name: Tohoku University
nav: Providers
network: true
overview: 'Tohoku University is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include University, Higher Education, Education, Research, and Japan.


  The Tohoku University catalog on APIs.io includes 1 JSON-LD context.


  Tohoku University''s developer surface includes support, engineering blog, documentation, and 19 more developer resources.'
plans:
- name: Tohoku University Plans Pricing
  plan_count: 2
  slug: tohoku-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: Tohoku University Rate Limits
  slug: tohoku-rate-limits
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 18.4
      score: 22.4
      weight: 0.15
    base: 23.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.05
  coverage:
    artifact_dirs: 16
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 4.5
    contract_quality: 23.9
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 24.0
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tohoku/tohoku-2026-06-20T195441.png
security:
- kind: authentication
  name: Tohoku University Authentication
  slug: tohoku-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Tohoku University Domain Security
  slug: tohoku-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tohoku
tags:
- University
- Higher Education
- Education
- Research
- Japan
- National University
- Public Research University
- Genomics
- Research Data
- Institutional Repository
- Identity Federation
- Course Catalog
- Library
- Open Access
- OAI-PMH
- GraphQL
website: https://www.tohoku.ac.jp/en/
---
