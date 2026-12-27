---
access_model:
  confidence: high
  label: Affiliation-gated
  onboarding: unknown
  pricing: free
  public: false
  source:
  - authentication
  - plans
  trial: false
  try_now: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 26.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: USTC's institution-operated authorization server, run by the Network Information Center and the hub every other campus system authenticates against. It speaks CAS 3.0, OAuth 2.0 authorization code (re
  name: USTC Unified Identity Authentication (id.ustc.edu.cn, formerly Passport SSO)
  slug: passport
- description: USTC's self-hosted Shibboleth IdP 5.2.2, publishing a 15KB SAML 2.0 EntityDescriptor for entityID https://idp.ustc.edu.cn/idp/shibboleth with a shibmd:Scope of ustc.edu.cn, SSO and SLO endpoints acros
  name: USTC Shibboleth Identity Provider (跨校资源认证中心)
  slug: idp
- description: The JSON API behind USTC's public course catalog application — semesters, the college tree, program trees, course search, course and lesson detail, exam lists, major lists and public timetables, acros
  name: USTC Course Catalog API (catalog.ustc.edu.cn)
  slug: catalog
- description: The USTC Open Source Software Mirror, operated by the campus Linux User Group (LUG @ USTC), is one of the largest open source mirror services among universities in mainland China, carrying Debian, Ubu
  name: USTC Open Source Software Mirror
  slug: mirrors
- description: A GitLab instance USTC runs on its own domain at git.ustc.edu.cn, with a second LUG-operated instance at git.lug.ustc.edu.cn. GitLab exposes a well-documented REST and GraphQL API, but that contract i
  name: USTC Campus GitLab
  slug: gitlab
- baseURL: https://id.ustc.edu.cn/cas
  baseurl_source: declared
  conformant_ops: 1
  description: Unauthenticated liveness check.
  name: University of Science and Technology of China Health API
  slug: ustc-health-api
- baseURL: https://id.ustc.edu.cn/cas
  baseurl_source: declared
  description: Enrollment status lookup by person identifier.
  name: University of Science and Technology of China Status API
  slug: ustc-status-api
artifact_total: 17
common:
- group: company
  title: ''
  type: Website
  url: https://en.ustc.edu.cn/
- group: docs
  title: ''
  type: Documentation
  url: https://id.ustc.edu.cn/doc/
- group: docs
  title: ''
  type: APIReference
  url: https://id.ustc.edu.cn/doc/status-api/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://id.ustc.edu.cn/doc/developer/
- group: other
  href: https://artifacts.apis.io/ustc/identity-federation/ustc-identity-federation.yml
  title: ''
  type: IdentityFederation
  url: identity-federation/ustc-identity-federation.yml
- group: learn
  title: ''
  type: CourseCatalog
  url: https://catalog.ustc.edu.cn/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://opac.lib.ustc.edu.cn/
- group: other
  title: ''
  type: ResearchComputing
  url: https://scc.ustc.edu.cn/
- group: build
  title: ''
  type: AITooling
  url: https://chat.ustc.edu.cn/
- group: other
  title: ''
  type: AIPolicy
  url: https://chat.ustc.edu.cn/ustchat/policies/ustchat-terms-of-use.html
- group: design
  href: https://artifacts.apis.io/ustc/conformance/ustc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ustc-conformance.yml
- group: design
  href: https://artifacts.apis.io/ustc/vocabulary/ustc-identity-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ustc-identity-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/ustc/examples/index.yml
  title: ''
  type: Examples
  url: examples/index.yml
- group: auth
  href: https://artifacts.apis.io/ustc/authentication/ustc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ustc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ustc/scopes/ustc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ustc-scopes.yml
- group: design
  href: https://artifacts.apis.io/ustc/lifecycle/ustc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ustc-lifecycle.yml
- group: operate
  title: ''
  type: Support
  url: https://ustcnet.ustc.edu.cn/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ustclug
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-science-and-technology-of-china/
- group: operate
  title: ''
  type: StatusPage
  url: https://mirrors.ustc.edu.cn/status/
- group: company
  title: ''
  type: Blog
  url: https://news.ustc.edu.cn/
- group: auth
  href: https://artifacts.apis.io/ustc/security/ustc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ustc-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ustc/plans/ustc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ustc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ustc/rate-limits/ustc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ustc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ustc/finops/ustc-finops.yml
  title: ''
  type: FinOps
  url: finops/ustc-finops.yml
- group: other
  href: https://artifacts.apis.io/ustc/review.yml
  title: ''
  type: Review
  url: review.yml
- group: design
  href: https://artifacts.apis.io/ustc/json-ld/ustc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ustc-context.jsonld
- group: docs
  href: https://artifacts.apis.io/ustc/ai-preferences/ustc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ustc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ustc/data-license/ustc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ustc-data-license.yml
coverage:
  detail: 'USTC operates real, institution-owned API surfaces and documents some of them well, but an unaffiliated caller cannot consume any of them. The unified identity authorization server at id.ustc.edu.cn publishes an anonymously readable OIDC discovery document and JWKS, yet a client_id exists only after a manual registration and filing process, and USTC states explicitly that applications not deployed on campus and not on a ustc.edu.cn domain are not supported at all — the clearest such statement found in this cohort. The enrollment status API returns 200 on its public health check and 401 on every business path, and requires both an administrator-issued bearer token and a registered source IP. The course catalog''s eighteen /api/teach/ routes answer 401 and the application declares itself restricted at /api/restricted. The library OPAC returns 200 with a prose refusal naming the caller''s off-campus IP address. The one fully public machine-readable contract is the SAML 2.0 metadata
    of the Shibboleth IdP at idp.ustc.edu.cn, which is why it is the centrepiece of this profile.

    This is a re-profile, and it moves in the opposite direction to the rest of this cohort. The June 2026 pass recorded two surfaces and no artifacts and concluded USTC had no documented API program; probing found a documented one that was simply never looked for. Nothing was removed for vendor misattribution because nothing vendor-attributed was ever here — no Figshare, Pure, Ex Libris, Dataverse or Canvas contract. The single vendor-product API found (GitLab at git.ustc.edu.cn) is recorded as a deployment with x-contract-operator: vendor and no specification saved.

    Not found, after probing: any OAI-PMH endpoint (lib.ustc.edu.cn/oai 404s, ir.lib.ustc.edu.cn does not resolve), any institutional repository under USTC''s own domain, any open-data portal (data.ustc.edu.cn does not resolve), any llms.txt, and any /.well-known catalog other than the OIDC discovery document. USTC''s own AI assistant is real and institution-operated — the Network Information Center runs it on DeepSeek — and its user agreement mentions API delivery, but no API documentation for it is published, so it is recorded as a pointer rather than a surface.'
  evidence:
  - status: 200
    url: https://idp.ustc.edu.cn/idp/shibboleth
  - status: 200
    url: https://id.ustc.edu.cn/cas/oidc/.well-known/openid-configuration
  - status: 200
    url: https://id.ustc.edu.cn/cas/oidc/jwks
  - status: 200
    url: https://id.ustc.edu.cn/doc/api/health
  - status: 200
    url: https://id.ustc.edu.cn/doc/status-api/
  - status: 200
    url: https://id.ustc.edu.cn/doc/developer/
  - status: 200
    url: https://id.ustc.edu.cn/doc/notice/
  - status: 200
    url: https://passport.ustc.edu.cn/serviceValidate
  - status: 200
    url: https://passport.ustc.edu.cn/healthcheck
  - status: 401
    url: https://id.ustc.edu.cn/doc/api/status/by-zjhm/P0529
  - status: 401
    url: https://id.ustc.edu.cn/cas/oauth2.0/profile
  - status: 200
    url: https://catalog.ustc.edu.cn/api/restricted
  - status: 401
    url: https://catalog.ustc.edu.cn/api/teach/semester/list
  - status: 200
    url: https://mirrors.ustc.edu.cn/status/
  - status: 200
    url: https://opac.lib.ustc.edu.cn/
  - status: 200
    url: https://chat.ustc.edu.cn/ustchat/policies/ustchat-terms-of-use.html
  - status: 200
    url: https://git.ustc.edu.cn/
  - status: 200
    url: https://scc.ustc.edu.cn/
  - status: 404
    url: https://lib.ustc.edu.cn/oai?verb=Identify
  - status: 404
    url: https://id.ustc.edu.cn/cas/oidc/register
  - status: 404
    url: https://mirrors.ustc.edu.cn/mirrorz.json
  reason: auth-required
  state: gated
created: '2026-06-03'
description: 'The University of Science and Technology of China (USTC, 中国科学技术大学) is a public research university in Hefei, Anhui, founded in 1958 under the Chinese Academy of Sciences, a member of the C9 League and ranked #63 in the QS World University Rankings 2025. USTC publishes no developer portal, no open-data platform and no institutional API program — but it is not the empty profile an earlier pass recorded. Its Network Information Center runs and DOCUMENTS a genuine identity platform: a first-party CAS 3.0 / OAuth 2.0 / OpenID Connect authorization server at id.ustc.edu.cn with an anonymously readable discovery document and JWKS, a developer manual with parameter tables and worked examples at id.ustc.edu.cn/doc/developer/, an enrollment-status query API with a published error table and a public health check, and a self-hosted Shibboleth 5.2.2 identity provider at idp.ustc.edu.cn whose SAML 2.0 metadata is the strongest machine-readable contract in this profile — federating into CARSI,
  the CAS Science Cloud AAI and eduGAIN. Beyond identity, USTC operates a course catalog with a live JSON API at catalog.ustc.edu.cn (401 to the public, and self-declaring restricted mode), the USTC Open Source Software Mirror on the university''s own APNIC allocation, a campus GitLab, a supercomputing centre, and its own DeepSeek-based AI assistant with a published user agreement. Every one of those surfaces is institution-operated; almost every one is gated to campus members, and USTC states plainly that applications outside the ustc.edu.cn domain are not supported. No vendor contract is attributed to USTC in this profile — no Figshare, Pure, Ex Libris, Dataverse or Canvas surface was found under its name.'
examples:
- key_count: 1
  name: University of Science and Technology of China Jwks Example
  slug: ustc-jwks-example
- key_count: 17
  name: University of Science and Technology of China Openid Configuration Example
  slug: ustc-openid-configuration-example
finops:
- has_sources: true
  method: generated
  name: University of Science and Technology of China Finops
  primary_unit: ''
  service_category: Education
  slug: ustc-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ustc.png
json_schemas:
- name: USTC Campus Enrollment Status API schemas
  property_count: 0
  slug: ustc-campus-status-schemas
jsonld:
- class_count: 13
  name: Ustc Context
  property_count: 2
  slug: ustc-context
layout: provider
modified: '2026-08-30'
name: University of Science and Technology of China
nav: Providers
network: true
overview: 'University of Science and Technology of China publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Health API, Status API, and 5 more. Tagged areas include University, Higher Education, Education, China, and C9 League.


  The University of Science and Technology of China catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  University of Science and Technology of China''s developer surface includes documentation, API reference, code examples, authentication, support, engineering blog, and 23 more developer resources.'
plans:
- name: University of Science and Technology of China Plans Pricing
  plan_count: 2
  slug: ustc-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: University of Science and Technology of China Rate Limits
  slug: ustc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: University of Science and Technology of China API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: ustc-rules
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 18.4
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.76
  coverage:
    artifact_dirs: 25
    catalog_earned: 56.3
    catalog_earned_first_party: 0.0
    catalog_gap: 58.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 17.4
    contract_quality: 29.9
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 29.8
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
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ustc/ustc-2026-06-20T200827.png
security:
- kind: authentication
  name: University of Science and Technology of China Authentication
  slug: ustc-authentication
  summary_line: 7 schemes
- kind: domain-security
  name: University of Science and Technology of China Domain Security
  slug: ustc-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: ustc
tags:
- University
- Higher Education
- Education
- China
- C9 League
- Chinese Academy of Sciences
- Research
- Identity Federation
- SSO
- Course Catalog
- Research Computing
- Open Source Mirror
website: https://en.ustc.edu.cn/
---
