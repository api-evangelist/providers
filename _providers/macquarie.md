---
access_model:
  confidence: high
  label: Free · No signup, no key
  onboarding: unknown
  pricing: free
  public: true
  source:
  - authentication
  - probes
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Macquarie operates its own Shibboleth identity provider at idp.mq.edu.au, publishing SAML 2.0 metadata anonymously at /idp/shibboleth and registered in the Australian Access Federation as entityID urn
  name: Macquarie University Identity Provider (Shibboleth / SAML 2.0)
  slug: idp-shibboleth
- description: Macquarie self-hosts its learning management system as iLearn at ilearn.mq.edu.au and the Moodle web services REST endpoint answers publicly with a structured invalidtoken error, so the service exists
  name: Macquarie University iLearn (Moodle) Web Services
  slug: ilearn-moodle-webservices
- description: The Macquarie University Library publishes six public repositories on GitHub as the mqlibrary organisation — an Alma toolkit (now archived), resource-sharing partner harvest and sync services, and sma
  name: Macquarie University Library Open-Source Tooling
  slug: library-alma-tools
- description: Macquarie's research-information system is Elsevier Pure, tenanted on Macquarie hosts — researchers.mq.edu.au for the public portal and research-management.mq.edu.au for the administrative side. The P
  name: Macquarie University Research Portal (Elsevier Pure)
  slug: research-portal-pure
- description: The Macquarie University Research Data Repository is Figshare for Institutions, tenanted at figshare.mq.edu.au with DOI prefix 10.25949 minted through DataCite as ARDCX.MQU. The data, the DOIs and the
  name: Macquarie University Research Data Repository (Figshare)
  slug: rdr-figshare
- description: The Macquarie course handbook runs on CourseLoop as tenant siteId mq-prod-pres, served at coursehandbook.mq.edu.au from a shared vendor API at api-ap-southeast-2.prod.courseloop.com. The curriculum da
  name: Macquarie University Course Handbook (CourseLoop)
  slug: course-handbook-courseloop
- description: Library discovery for Macquarie runs on Ex Libris Primo at multisearch.mq.edu.au. The holdings are Macquarie's; Primo and the Alma platform beneath it are Ex Libris's, and the Alma/Primo APIs are gate
  name: Macquarie University Library MultiSearch (Ex Libris Primo)
  slug: library-multisearch-primo
- baseURL: https://research-management.mq.edu.au/ws/oai
  baseurl_source: declared
  description: OAI-PMH 2.0 verbs for incremental metadata harvesting.
  name: Macquarie University Harvesting API
  slug: macquarie-harvesting-api
artifact_total: 15
common:
- group: company
  title: ''
  type: Website
  url: https://www.mq.edu.au/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mqlibrary
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/macquarie-university/
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.mq.edu.au/idp/shibboleth
- group: other
  title: ''
  type: IdentityFederation
  url: https://md.aaf.edu.au/aaf-metadata.xml
- group: other
  title: ''
  type: ResearchRepository
  url: https://researchers.mq.edu.au/
- group: other
  title: ''
  type: ResearchRepository
  url: https://figshare.mq.edu.au/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://coursehandbook.mq.edu.au/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://multisearch.mq.edu.au/
- group: other
  title: ''
  type: AIPolicy
  url: https://policies.mq.edu.au/document/view.php?id=394
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.mq.edu.au/document/view.php?id=107
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.mq.edu.au/document/view.php?id=234
- group: docs
  title: ''
  type: Documentation
  url: https://libguides.mq.edu.au/research_data_repository
- group: operate
  title: ''
  type: Support
  url: https://policies.mq.edu.au/contact.php
- group: design
  href: https://artifacts.apis.io/macquarie/conformance/macquarie-domain-standards.yml
  title: ''
  type: Conformance
  url: conformance/macquarie-domain-standards.yml
- group: auth
  href: https://artifacts.apis.io/macquarie/authentication/macquarie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/macquarie-authentication.yml
- group: auth
  href: https://artifacts.apis.io/macquarie/security/macquarie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/macquarie-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/macquarie/plans/macquarie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/macquarie-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/macquarie/rate-limits/macquarie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/macquarie-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/macquarie/finops/macquarie-finops.yml
  title: ''
  type: FinOps
  url: finops/macquarie-finops.yml
- group: other
  href: https://artifacts.apis.io/macquarie/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/macquarie/terms/macquarie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/macquarie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/macquarie/privacy/macquarie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/macquarie-privacy-policy.yml
created: '2026-06-03'
description: 'Macquarie University is a public research university in Sydney, Australia. Its programmable footprint is small, real, and almost entirely indirect: it operates no developer portal, no open-data platform, and no central API programme. The one institution-operated, keyless, machine-readable API surface found is the Macquarie University Research Portal OAI-PMH endpoint at research-management.mq.edu.au, which serves 114,062 publication records and a person registry over OAI-PMH 2.0 with five metadata formats and no authentication. Beyond it, Macquarie operates a Shibboleth SAML identity provider registered in the Australian Access Federation, a self-hosted Moodle (iLearn) whose web services are credential-gated, and a public library GitHub organisation whose code consumes Ex Libris Alma rather than exposing anything. Everything else that looks like a Macquarie API is a vendor''s contract running under Macquarie''s name — Figshare for the research data repository, Elsevier Pure
  for the research portal, CourseLoop for the course handbook, Ex Libris Primo for library discovery. Those relationships are recorded here as tenant surfaces; the vendors'' contracts are not.'
examples:
- key_count: 6
  name: Macquarie University Oai Pmh Examples
  slug: macquarie-oai-pmh-examples
finops:
- has_sources: true
  method: generated
  name: Macquarie University Finops
  primary_unit: ''
  service_category: Education
  slug: macquarie-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/macquarie.png
layout: provider
modified: '2026-08-30'
name: Macquarie University
nav: Providers
network: true
overview: 'Macquarie University publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Harvesting API, and 7 more. Tagged areas include University, Higher Education, Education, Australia, and Group of Eight Peer.


  The Macquarie University catalog on APIs.io includes 1 Spectral governance ruleset.


  Macquarie University''s developer surface includes documentation, support, authentication, and 20 more developer resources.'
plans:
- name: Macquarie University Plans Pricing
  plan_count: 2
  slug: macquarie-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: Macquarie University Rate Limits
  slug: macquarie-rate-limits
rules:
- authorship: derived
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Macquarie University — oai pmh rules
  rule_count: 6
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 1
  slug: macquarie-oai-pmh-spectral-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 18.4
      score: 18.7
      weight: 0.15
    base: 36.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.78
  coverage:
    artifact_dirs: 19
    catalog_earned: 44.8
    catalog_earned_first_party: 5.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 26.5
    contract_quality: 62.1
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 36.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/macquarie/macquarie-2026-06-20T184829.png
security:
- kind: authentication
  name: Macquarie University Authentication
  slug: macquarie-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: Macquarie University Domain Security
  slug: macquarie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: macquarie
tags:
- University
- Higher Education
- Education
- Australia
- Group of Eight Peer
- Research Data
- Research Repository
- Metadata Harvesting
- OAI-PMH
- Identity Federation
- Library
- Course Catalog
website: https://www.mq.edu.au/
---
