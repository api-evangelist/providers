---
access_model:
  confidence: medium
  gated: none
  gated_conflict: 'x-api-posture: private but 6 published API entries'
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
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
api_count: 6
apis:
- description: The university's own Shibboleth identity provider, and the only credential-free, machine-readable contract anywhere in this profile. https://idp.tju.edu.cn/idp/shibboleth returns HTTP 200 and 14,410 b
  name: Tianjin University Shibboleth Identity Provider (SAML 2.0 metadata)
  slug: shibboleth-idp
- description: 'The same identity provider seen from the federation side. Tianjin University''s IdP is registered in CARSI — the CERNET Authentication and Resource Sharing Infrastructure, registration authority https:'
  name: CARSI / eduGAIN Federation Registration (entity 671640)
  slug: carsi-edugain
- description: Tianjin University is a Crossref member in its own right — member id 34483, DOI prefix 10.55582 — and is also present in the Crossref Open Funder Registry under funder ids 501100004517 and 50110001564
  name: Crossref Membership (member 34483, prefix 10.55582)
  slug: crossref
- description: Tianjin University's Research Organization Registry record — the canonical machine-readable identifier for the institution as an entity, and the join key the other registries in this profile resolve a
  name: ROR Registration (https://ror.org/012tb2g32)
  slug: ror
- description: The library's unified discovery front end at find.lib.tju.edu.cn, reachable from outside the campus network and serving a real single-page application titled 统一检索. It publishes no machine-readable con
  name: TJU Library Unified Discovery (统一检索)
  slug: library-discovery
- description: 'Three university systems resolve into TJU''s own address block but are unreachable from outside the campus network: the institutional repository ir.lib.tju.edu.cn and the library OPAC opac.lib.tju.edu.'
  name: Campus-Network-Gated Systems (repository, OPAC, portal)
  slug: campus-gated-systems
artifact_total: 12
common:
- group: company
  title: ''
  type: Website
  url: https://en.tju.edu.cn/
- group: other
  href: https://artifacts.apis.io/tianjin/identity-federation/tianjin-identity-federation.yml
  title: ''
  type: IdentityFederation
  url: identity-federation/tianjin-identity-federation.yml
- group: auth
  href: https://artifacts.apis.io/tianjin/authentication/tianjin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tianjin-authentication.yml
- group: design
  href: https://artifacts.apis.io/tianjin/conformance/tianjin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tianjin-conformance.yml
- group: build
  title: ''
  type: LibraryCatalog
  url: https://find.lib.tju.edu.cn/
- group: company
  title: ''
  type: Blog
  url: https://news.tju.edu.cn/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/TJUBlockchainLab
- group: company
  title: ''
  type: LinkedIn
  url: https://cn.linkedin.com/school/tianjinuniversity/
- group: auth
  href: https://artifacts.apis.io/tianjin/security/tianjin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tianjin-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tianjin/plans/tianjin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tianjin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tianjin/rate-limits/tianjin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tianjin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tianjin/finops/tianjin-finops.yml
  title: ''
  type: FinOps
  url: finops/tianjin-finops.yml
- group: other
  href: https://artifacts.apis.io/tianjin/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'Tianjin University (天津大学, TJU) is a national public research university in Tianjin, China, founded in 1895 as Peiyang University and recognised as the oldest modern university in the country. It publishes no public API, no developer portal, no open data portal and no specification of any kind: www.tju.edu.cn returns 404 for robots.txt, llms.txt, .well-known/security.txt and .well-known/openid-configuration, and api., data., open., developer. and dev.tju.edu.cn do not resolve. What it does operate — and this is the finding that separates it from most of this cohort — is its own Shibboleth SAML 2.0 identity provider at idp.tju.edu.cn, on the university''s own CERNET address with no vendor CNAME, registered as entity 671640 in CARSI, China''s national research-and-education identity federation, and visible in eduGAIN since October 2019. Its metadata document is credential-free, machine-readable and genuinely the institution''s own engineering rather than a vendor''s contract running
  under the university''s name. Beyond that the estate is a set of relationships and gated systems: a Crossref membership with its own DOI prefix but only eleven registered DOIs, a ROR registration, a library discovery front end that answers only an SPA shell, and an institutional repository, OPAC and campus portal that resolve into TJU''s own address block but redirect every off-campus request to a soft-403 network notice. There is no DataCite membership and no reachable OAI-PMH endpoint.'
finops:
- has_sources: true
  method: generated
  name: Tianjin University Finops
  primary_unit: ''
  service_category: Education
  slug: tianjin-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tianjin.png
jsonld:
- class_count: 8
  name: Tianjin Context
  property_count: 3
  slug: tianjin-context
layout: provider
modified: '2026-09-01'
name: Tianjin University
nav: Providers
network: true
overview: 'Tianjin University is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Higher Education, University, Research, and China.


  The Tianjin University catalog on APIs.io includes 1 JSON-LD context.


  Tianjin University''s developer surface includes authentication, engineering blog, GitHub presence, and 10 more developer resources.'
plans:
- name: Tianjin University Plans Pricing
  plan_count: 2
  slug: tianjin-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Tianjin University Rate Limits
  slug: tianjin-rate-limits
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 18.4
      score: 12.4
      weight: 0.15
    base: 16.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.32
  coverage:
    artifact_dirs: 12
    catalog_earned: 47.0
    catalog_earned_first_party: 0.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 20.3
    developer_ergonomics: 14.0
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 15.3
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
screenshot: https://apis.io/screenshots/tianjin/tianjin-2026-06-20T195443.png
security:
- kind: authentication
  name: Tianjin University Authentication
  slug: tianjin-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Tianjin University Domain Security
  slug: tianjin-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: tianjin
tags:
- Education
- Higher Education
- University
- Research
- China
- Tianjin
- Double First-Class
- Project 985
- Identity Federation
- Shibboleth
- SAML
- SSO
- Library
- Research Repository
- Persistent Identifiers
website: https://en.tju.edu.cn/
---
