---
access_model:
  confidence: high
  label: Free · Open, no registration
  onboarding: unknown
  pricing: free
  public: true
  source:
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
  score: 21.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SAML 2.0 / Shibboleth identity provider metadata for the University of Rochester, published machine-readably at its own entityID. The EntityDescriptor carries an IDPSSODescriptor supporting SAML 1.1 a
  name: University of Rochester Shibboleth Identity Provider
  slug: shibboleth-idp
- description: 'URRR is the University of Rochester''s current research data repository. It is a Figshare tenancy: Rochester''s data, Rochester''s DOIs, and Rochester''s curation, on a platform Figshare operates and whos'
  name: University of Rochester Research Repository (URRR) — Figshare tenancy
  slug: urrr-figshare-tenancy
- description: River Campus Libraries discovery runs on Ex Libris Primo VE under the institution-specific view identifier 01ROCH_INST:UR01, hosted at rochester.primo.exlibrisgroup.com. The catalogue and its holdings
  name: University of Rochester Library Discovery — Ex Libris Primo VE tenancy
  slug: primo-discovery-tenancy
- baseURL: https://urresearch.rochester.edu/oai2
  baseurl_source: declared
  description: OAI-PMH 2.0 metadata harvesting verbs
  name: University of Rochester Oai Pmh API
  slug: university-of-rochester-oai-pmh-api
artifact_total: 9
common:
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/rochester-rcl/irplus/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.rochester.edu/
- group: other
  title: ''
  type: ResearchRepository
  url: https://urresearch.rochester.edu/
- group: other
  title: ''
  type: ResearchRepository
  url: https://rochester.figshare.com/
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.rochester.edu/idp/shibboleth
- group: build
  title: ''
  type: LibraryCatalog
  url: https://rochester.primo.exlibrisgroup.com/discovery/search?vid=01ROCH_INST:UR01
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.rochester.edu/registrar/
- group: other
  title: ''
  type: ResearchComputing
  url: https://circ.rochester.edu/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.rochester.edu/ai/
- group: build
  title: ''
  type: AITooling
  url: https://tech.rochester.edu/services/artificial-intelligence/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/rochester-rcl
- group: operate
  title: ''
  type: Support
  url: https://tech.rochester.edu/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rochester.edu/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rochester.edu/policies/
- group: other
  title: ''
  type: Accessibility
  url: https://www.rochester.edu/accessibility.html
- group: company
  title: ''
  type: Blog
  url: https://www.rochester.edu/newscenter/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.rochester.edu/newscenter/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-rochester/
- group: auth
  href: https://artifacts.apis.io/university-of-rochester/security/university-of-rochester-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-rochester-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-rochester/plans/university-of-rochester-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-rochester-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-rochester/rate-limits/university-of-rochester-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-rochester-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-rochester/finops/university-of-rochester-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-rochester-finops.yml
- group: design
  href: https://artifacts.apis.io/university-of-rochester/conformance/university-of-rochester-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-rochester-conformance.yml
- group: other
  href: https://artifacts.apis.io/university-of-rochester/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'The University of Rochester is a private research university in Rochester, New York, and an AAU member, ranked #236 in the QS World University Rankings 2025. It operates no central public developer portal and no public API programme, and its programmable footprint is small, decentralised, and concentrated in the libraries. Two surfaces are genuinely institution-operated and were verified live in August 2026: an OAI-PMH 2.0 metadata harvesting interface at urresearch.rochester.edu/oai2 for UR Research, the legacy institutional repository, which runs on IR+ — repository software the River Campus Libraries themselves wrote and released under Apache 2.0 — and a Shibboleth SAML 2.0 identity provider at idp.rochester.edu publishing scoped federation metadata at its own entityID. Everything else the institution appears to publish is a vendor''s contract running under its name: the University of Rochester Research Repository (URRR) is a Figshare tenancy at rochester.figshare.com and
  library discovery is an Ex Libris Primo VE tenancy at rochester.primo.exlibrisgroup.com. Those tenancies are real institutional facts and are recorded as such, but the contracts describing them belong to Figshare and Ex Libris, not to Rochester. Administrative systems — the student information system, HR, finance, and course/registrar data — are gated behind institutional identity and are not publicly documented. The River Campus Libraries maintain an active public GitHub organisation (rochester-rcl, 112 repositories) of digital-library and preservation tooling, which is the clearest evidence of the institution''s own engineering output.'
finops:
- has_sources: true
  method: generated
  name: University of Rochester Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-rochester-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-rochester.png
layout: provider
modified: '2026-08-30'
name: University of Rochester
nav: Providers
network: true
overview: 'University of Rochester publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Oai Pmh API, and 3 more. Tagged areas include University, Higher Education, Education, United States, and New York.


  The University of Rochester catalog on APIs.io includes 1 Spectral governance ruleset.


  University of Rochester''s developer surface includes GitHub presence, support, engineering blog, and 21 more developer resources.'
plans:
- name: University of Rochester Plans Pricing
  plan_count: 2
  slug: university-of-rochester-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: University of Rochester Rate Limits
  slug: university-of-rochester-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: University of Rochester API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: university-of-rochester-rules
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 18.4
      score: 14.3
      weight: 0.15
    - against: base
      contribution: -2.3
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 23.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.11
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 16.7
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  open_source:
    applies: true
    score: 0.0
  previous_composite: 20.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/university-of-rochester/university-of-rochester-2026-06-20T200223.png
security:
- kind: domain-security
  name: University of Rochester Domain Security
  slug: university-of-rochester-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: university-of-rochester
tags:
- University
- Higher Education
- Education
- United States
- New York
- Private Research University
- Association of American Universities
- Research Repository
- Institutional Repository
- OAI-PMH
- Identity Federation
- Library
- Research Computing
website: https://www.rochester.edu/
---
