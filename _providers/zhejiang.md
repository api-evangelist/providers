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
  score: 23.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Zhejiang University operates a Shibboleth SAML 2.0 Identity Provider, entityID https://idp.zju.edu.cn/idp/shibboleth, registered in CARSI (the CERNET Authentication and Resource Sharing Infrastructure
  name: Shibboleth Identity Provider (SAML 2.0)
  slug: shibboleth
- description: ZJU's unified identity authentication platform — a Central Authentication Service (CAS) single sign-on login fronting campus systems. It supports username/password, QR-code scanning and third-party ha
  name: Unified Identity Authentication (CAS / SSO)
  provenance: unpublished
  slug: sso
- baseURL: https://mirrors.zju.edu.cn
  baseurl_source: declared
  conformant_ops: 1
  description: The machine-readable mirror service catalog.
  name: Zhejiang University Catalog API
  slug: zhejiang-catalog-api
- baseURL: https://mirrors.zju.edu.cn
  baseurl_source: declared
  description: The mirrored package/distribution trees themselves.
  name: Zhejiang University Repositories API
  slug: zhejiang-repositories-api
artifact_total: 14
common:
- group: company
  title: ''
  type: Website
  url: https://www.zju.edu.cn/english/
- group: company
  title: ''
  type: WebsiteChinese
  url: https://www.zju.edu.cn/
- group: other
  href: https://artifacts.apis.io/zhejiang/identity-federation/zhejiang-identity-federation.yml
  title: ''
  type: IdentityFederation
  url: identity-federation/zhejiang-identity-federation.yml
- group: design
  href: https://artifacts.apis.io/zhejiang/conformance/zhejiang-education-standards.yml
  title: ''
  type: Conformance
  url: conformance/zhejiang-education-standards.yml
- group: other
  title: ''
  type: ResearchComputing
  url: https://mirrors.zju.edu.cn/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://libweb.zju.edu.cn/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://zdbk.zju.edu.cn/jwglxt/xtgl/login_slogin.html
- group: other
  title: ''
  type: ProductPage
  url: https://mirrors.zju.edu.cn/
- group: docs
  title: ''
  type: Documentation
  url: https://mirrors.zju.edu.cn/docs/
- group: operate
  title: ''
  type: Support
  url: https://github.com/ZJUSCT/mirror-issues
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ZJUSCT
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zjulug
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/zhejiang-university/
- group: auth
  href: https://artifacts.apis.io/zhejiang/authentication/zhejiang-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zhejiang-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zhejiang/scopes/zhejiang-scopes.yml
  title: ''
  type: Scopes
  url: scopes/zhejiang-scopes.yml
- group: design
  href: https://artifacts.apis.io/zhejiang/errors/zhejiang-errors.yml
  title: ''
  type: Errors
  url: errors/zhejiang-errors.yml
- group: design
  href: https://artifacts.apis.io/zhejiang/rules/zhejiang-rules.yml
  title: ''
  type: Rules
  url: rules/zhejiang-rules.yml
- group: design
  href: https://artifacts.apis.io/zhejiang/vocabulary/zhejiang-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zhejiang-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zhejiang/lifecycle/zhejiang-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zhejiang-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zhejiang/json-ld/zhejiang-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zhejiang-context.jsonld
- group: auth
  href: https://artifacts.apis.io/zhejiang/security/zhejiang-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zhejiang-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zhejiang/security/zhejiang-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zhejiang-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/zhejiang/plans/zhejiang-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zhejiang-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zhejiang/rate-limits/zhejiang-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zhejiang-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zhejiang/finops/zhejiang-finops.yml
  title: ''
  type: FinOps
  url: finops/zhejiang-finops.yml
- group: other
  href: https://artifacts.apis.io/zhejiang/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'Zhejiang University (浙江大学, ZJU) is a comprehensive public research university in Hangzhou, Zhejiang Province, China — a C9 League and Double First-Class institution, ranked in the QS World University Rankings top 50, with strengths across AI, engineering, medicine, agriculture and the sciences. ZJU operates no central developer portal, no open data portal, no institution-operated research data repository and no documented public application API. Its verified institution-operated programmable footprint is three surfaces, all under its own zju.edu.cn registrable domain: a public open source software mirror at mirrors.zju.edu.cn that publishes a genuinely machine-readable service catalog (the MirrorZ data contract, 63 mirrored repositories, anonymous read); a Shibboleth SAML 2.0 Identity Provider registered in CARSI and reachable through eduGAIN; and a CAS unified single sign-on platform. Everything else on the public estate is either vendor software running on a ZJU hostname
  — the Huiwen library catalog, the undergraduate teaching management platform, the faculty profile system — or is gated behind campus network access. The library catalog has been deliberately withdrawn from the public internet. No OpenAPI, AsyncAPI, GraphQL, MCP server, agent card, robots.txt, security.txt or llms.txt is published anywhere on the institution''s own surface.'
examples:
- key_count: 6
  name: Zhejiang University Mirrorz Example
  slug: zhejiang-mirrorz-example
finops:
- has_sources: true
  method: generated
  name: Zhejiang University Finops
  primary_unit: ''
  service_category: Education
  slug: zhejiang-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zhejiang.png
json_schemas:
- name: Zhejiang University MirrorZ catalog document
  property_count: 4
  slug: zhejiang-mirrorz-document
jsonld:
- class_count: 13
  name: Zhejiang Context
  property_count: 3
  slug: zhejiang-context
layout: provider
modified: '2026-08-19'
name: Zhejiang University
nav: Providers
network: true
overview: 'Zhejiang University publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Catalog API and Repositories API. Tagged areas include University, Higher Education, Education, Research, and China.


  The Zhejiang University catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zhejiang University''s developer surface includes documentation, support, authentication, and 23 more developer resources.'
plans:
- name: Zhejiang University Plans Pricing
  plan_count: 2
  slug: zhejiang-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: Zhejiang University Rate Limits
  slug: zhejiang-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Zhejiang University API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: zhejiang-rules
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 18.4
      score: 22.4
      weight: 0.15
    base: 24.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.69
  coverage:
    artifact_dirs: 22
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 3.8
    contract_quality: 28.7
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 24.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/zhejiang/zhejiang-2026-06-20T201856.png
security:
- kind: authentication
  name: Zhejiang University Authentication
  slug: zhejiang-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Zhejiang University Domain Security
  slug: zhejiang-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Zhejiang University Vulnerability Disclosure
  slug: zhejiang-vulnerability-disclosure
  summary_line: no policy recorded
slug: zhejiang
tags:
- University
- Higher Education
- Education
- Research
- China
- C9 League
- Double First-Class
- Identity Federation
- SSO
- Open Source Mirror
- Library
website: https://www.zju.edu.cn/english/
---
