---
access_model:
  confidence: high
  label: Free · open data needs no account; identity plane is not self-service
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
  - plans
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: King Saud University Agentic Access
  operation_count: 18
  slug: king-saud-university-agentic-access
  summary_line: 18 operations · 6 acting · 1 human-in-the-loop
api_count: 6
apis:
- description: King Saud University's SAML 2.0 identity provider is published into the eduGAIN interfederation metadata by the Maeen Identity Federation (https://www.maeen.sa, federation code SA-MIF, an eduGAIN memb
  name: King Saud University identity provider in eduGAIN (via Maeen)
  slug: edugain-idp
- description: King Saud University is Crossref member 19827 and owns DOI prefix 10.33948, under which Crossref reports 1,521 registered DOIs (354 current, 1,167 backfile) as of 2026-09-01. The university's scholarl
  name: Crossref membership and DOI prefix
  slug: crossref
- description: King Saud University is registered in the Research Organization Registry as https://ror.org/02f81g417, the canonical machine-readable identifier for the institution in scholarly infrastructure. Confir
  name: Research Organization Registry identifier
  slug: ror
- description: King Saud University's learning management system is a Blackboard Learn SaaS tenancy fronted by a university hostname. Requesting it returns a SAML AuthnRequest to the university's own identity provid
  name: KSU learning management system (Blackboard Learn SaaS tenancy)
  slug: blackboard-lms
- baseURL: https://data.ksu.edu.sa
  baseurl_source: declared
  description: Stable distributions of King Saud University open datasets.
  name: King Saud University Datasets API
  slug: king-saud-university-datasets-api
- baseURL: https://iam.ksu.edu.sa
  baseurl_source: contract
  conformant_ops: 3
  description: OAuth 2.0 and OpenID Connect endpoints of the King Saud University authorization server.
  name: King Saud University Identity API
  slug: king-saud-university-identity-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/king-saud-university/agentic-access/king-saud-university-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/king-saud-university-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/king-saud-university/rules/king-saud-university-rules.yml
  title: ''
  type: Spectral
  url: rules/king-saud-university-rules.yml
- group: design
  href: https://artifacts.apis.io/king-saud-university/json-ld/king-saud-university-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/king-saud-university-context.jsonld
- group: design
  href: https://artifacts.apis.io/king-saud-university/vocabulary/king-saud-university-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/king-saud-university-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/king-saud-university/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/king-saud-university/data-model/king-saud-university-data-model.yml
  title: ''
  type: DataModel
  url: data-model/king-saud-university-data-model.yml
- group: auth
  href: https://artifacts.apis.io/king-saud-university/scopes/king-saud-university-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/king-saud-university-scopes.yml
- group: design
  href: https://artifacts.apis.io/king-saud-university/errors/king-saud-university-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/king-saud-university-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/king-saud-university/llms/king-saud-university-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/king-saud-university-llms.txt
- group: agent
  href: https://artifacts.apis.io/king-saud-university/well-known/king-saud-university-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/king-saud-university-well-known.yml
- group: other
  href: https://artifacts.apis.io/king-saud-university/hosts/king-saud-university-hosts.yml
  title: ''
  type: Hosts
  url: hosts/king-saud-university-hosts.yml
- group: build
  href: https://artifacts.apis.io/king-saud-university/integrations/king-saud-university-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/king-saud-university-integration-edges.yml
- group: start
  title: ''
  type: Login
  url: https://community.ksu.edu.sa/ar/user/login
- group: other
  title: ''
  type: Leadership
  url: https://ksu.edu.sa/en/leadership
- group: company
  title: ''
  type: Website
  url: https://ksu.edu.sa/en
- group: other
  title: ''
  type: OpenData
  url: https://data.ksu.edu.sa/ar
- group: docs
  title: ''
  type: APIReference
  url: https://data.ksu.edu.sa/ar/api/guide
- group: docs
  title: ''
  type: Documentation
  url: https://data.ksu.edu.sa/ar/node/1163
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ksu.edu.sa/ar/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ksu.edu.sa/ar/privacy
- group: other
  title: ''
  type: IdentityFederation
  url: https://technical.edugain.org/entities?id=671188
- group: auth
  title: ''
  type: Authentication
  url: https://iam.ksu.edu.sa/.well-known/openid-configuration
- group: build
  title: ''
  type: AITooling
  url: https://thakaa.ksu.edu.sa/en
- group: build
  title: ''
  type: LibraryCatalog
  url: https://library.ksu.edu.sa/en
- group: company
  title: ''
  type: Blog
  url: https://news.ksu.edu.sa/ar
- group: operate
  title: ''
  type: Support
  url: https://ksu.edu.sa/en/apps
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/king-saud-university/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/_KSU
- group: auth
  href: https://artifacts.apis.io/king-saud-university/security/king-saud-university-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/king-saud-university-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/king-saud-university/plans/king-saud-university-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/king-saud-university-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/king-saud-university/rate-limits/king-saud-university-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/king-saud-university-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/king-saud-university/finops/king-saud-university-finops.yml
  title: ''
  type: FinOps
  url: finops/king-saud-university-finops.yml
- group: design
  href: https://artifacts.apis.io/king-saud-university/conformance/king-saud-university-conformance.yml
  title: ''
  type: Conformance
  url: conformance/king-saud-university-conformance.yml
- group: design
  href: https://artifacts.apis.io/king-saud-university/lifecycle/king-saud-university-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/king-saud-university-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/king-saud-university/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/king-saud-university/terms/king-saud-university-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/king-saud-university-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/king-saud-university/privacy/king-saud-university-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/king-saud-university-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/king-saud-university/eligibility/king-saud-university-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/king-saud-university-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/king-saud-university/data-license/king-saud-university-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/king-saud-university-data-license.yml
coverage:
  checked: '2026-12-12'
  detail: Provider's open-data portal and identity docs are HTML only, no published spec.
  evidence:
  - status: 200
    url: https://data.ksu.edu.sa/ar/api/guide
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-03'
description: 'King Saud University (جامعة الملك سعود, KSU) is Saudi Arabia''s oldest public research university, founded in Riyadh in 1957. Contrary to the 2026-06-03 review of this profile, KSU does operate public, machine-readable surfaces on its own domain — they are documented only in Arabic, which is why an English-language review missed them. Its Data Management Office publishes an institutional open-data programme at data.ksu.edu.sa: 852 dataset distribution files across seven dataset families in JSON, XML, RDF/XML, CSV and XLSX, unauthenticated, under a KSU-authored open-data licence, on a declared annual cadence, with an Arabic API guide and a 13-page reference PDF. Separately, the university runs its own identity plane at iam.ksu.edu.sa, which serves a public OpenID Connect discovery document and RFC 8414 authorization-server metadata, and whose SAML 2.0 identity provider is registered in eduGAIN through the Saudi Maeen Identity Federation. What KSU does NOT publish is a developer
  programme: there is no developer portal, no API reference in English, no OpenAPI, no apis.json, no llms.txt, no status page and no self-service client registration — the advertised OAuth registration endpoint answers 404. The filtered open-data query API the university still documents has been withdrawn from its own router. Everything else students and staff touch — Edugate, MyKSU, the Blackboard LMS, the library catalogue — is either a gated end-user application or a vendor platform running under a KSU hostname.'
finops:
- has_sources: true
  method: generated
  name: King Saud University Finops
  primary_unit: ''
  service_category: Education
  slug: king-saud-university-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/king-saud-university.png
json_schemas:
- name: King Saud University Open Data — dataset record shapes
  property_count: 0
  slug: king-saud-university-open-data-datasets
jsonld:
- class_count: 11
  name: King Saud University Context
  property_count: 2
  slug: king-saud-university-context
layout: provider
modified: '2026-09-01'
name: King Saud University
nav: Providers
network: true
overview: 'King Saud University is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Datasets API, Identity API, and 4 more. Tagged areas include Education, Higher Education, University, Public Research University, and Saudi Arabia.


  The King Saud University catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  King Saud University''s developer surface includes API reference, documentation, authentication, engineering blog, support, and 34 more developer resources.'
plans:
- name: King Saud University Plans Pricing
  plan_count: 2
  slug: king-saud-university-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: King Saud University Rate Limits
  slug: king-saud-university-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: King Saud University API Rules
  rule_count: 63
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 3
  slug: king-saud-university-rules
scopes:
- name: King Saud University Scopes
  scope_count: 6
  slug: king-saud-university-scopes
  summary_line: 6 scopes
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 18.4
      score: 37.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.84
  coverage:
    artifact_dirs: 38
    catalog_earned: 66.3
    catalog_earned_first_party: 16.0
    catalog_gap: 48.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 27.6
    developer_ergonomics: 36.6
    discoverability: 64.3
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 38.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 37.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/king-saud-university/king-saud-university-2026-06-20T184048.png
security:
- kind: authentication
  name: King Saud University Authentication
  slug: king-saud-university-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: King Saud University Domain Security
  slug: king-saud-university-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: king-saud-university-identity-auth-code-flow
  slug: king-saud-university-identity-auth-code-flow
  url: https://artifacts.apis.io/king-saud-university/skills/king-saud-university-identity-auth-code-flow.md
slug: king-saud-university
tags:
- Education
- Higher Education
- University
- Public Research University
- Saudi Arabia
- Middle East
- Riyadh
- Open Data
- Research Data
- Identity Federation
- SSO
- Research
- Linked Data
website: https://ksu.edu.sa/en
---
