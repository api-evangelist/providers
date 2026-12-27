---
access_model:
  confidence: high
  label: Free · thirteen interfaces open, the rest by institutional application
  onboarding: unknown
  pricing: free
  public: true
  source:
  - authentication
  - probed
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Tongji University Agentic Access
  operation_count: 42
  slug: tongji-agentic-access
  summary_line: 42 operations · 3 acting
api_count: 8
apis:
- description: Tongji University's own SAML 2.0 identity provider, registered into eduGAIN by CARSI, the CERNET Authentication and Resource Sharing Infrastructure — China's national research and education identity f
  name: Tongji University Shibboleth Identity Provider (CARSI / eduGAIN)
  slug: identity-provider
- description: Tongji University is registered in the Research Organization Registry with ROR ID https://ror.org/03rc6as71 (同济大学, Shanghai, China). This is a registry membership, not a contract the university publis
  name: ROR Organization Registration
  slug: ror
- baseURL: https://api.tongji.edu.cn
  baseurl_source: declared
  description: Asynchronous speech-recognition and document-OCR services offered to campus applications by the Tongji University Information Office.
  name: Tongji University AI Services API
  slug: tongji-ai-services-api
- baseURL: https://api.tongji.edu.cn
  baseurl_source: declared
  description: Contract, equipment-asset and purchase-requisition records drawn from the university procurement and asset-management systems.
  name: Tongji University Assets and Procurement API
  slug: tongji-assets-and-procurement-api
- baseURL: https://api.tongji.edu.cn
  baseurl_source: declared
  description: Identity, qualification, degree, enrolment and insurance verification services backed by national and Shanghai municipal education data sources.
  name: Tongji University Education Data Verification API
  slug: tongji-education-data-verification-api
- baseURL: https://api.tongji.edu.cn
  baseurl_source: declared
  description: Library gate-access and loan records from the Tongji University Library systems.
  name: Tongji University Library API
  slug: tongji-library-api
- baseURL: https://api.tongji.edu.cn
  baseurl_source: declared
  conformant_ops: 10
  description: Openly callable code tables (metadata dictionaries) that define the controlled vocabularies used across every other Open Platform interface.
  name: Tongji University Reference Metadata API
  slug: tongji-reference-metadata-api
- baseURL: https://api.tongji.edu.cn
  baseurl_source: declared
  description: Patent, software-copyright, project, funding, award, publication and monograph records from the university research-management systems.
  name: Tongji University Research API
  slug: tongji-research-api
artifact_total: 36
common:
- group: agent
  href: https://artifacts.apis.io/tongji/agentic-access/tongji-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tongji-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tongji/rules/tongji-rules.yml
  title: ''
  type: Spectral
  url: rules/tongji-rules.yml
- group: design
  href: https://artifacts.apis.io/tongji/rules/tongji-open-platform-rules.yml
  title: ''
  type: Spectral
  url: rules/tongji-open-platform-rules.yml
- group: design
  href: https://artifacts.apis.io/tongji/vocabulary/tongji-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tongji-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tongji/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tongji/data-model/tongji-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tongji-data-model.yml
- group: design
  href: https://artifacts.apis.io/tongji/conventions/tongji-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tongji-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tongji/authentication/tongji-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tongji-authentication.yml
- group: design
  href: https://artifacts.apis.io/tongji/errors/tongji-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tongji-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tongji/conformance/tongji-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tongji-conformance.yml
- group: other
  href: https://artifacts.apis.io/tongji/hosts/tongji-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tongji-hosts.yml
- group: build
  href: https://artifacts.apis.io/tongji/integrations/tongji-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tongji-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tongji/vendors/tongji-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tongji-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.tongji.edu.cn/
- group: company
  title: ''
  type: Website
  url: https://en.tongji.edu.cn/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.tongji.edu.cn/docs
- group: docs
  title: ''
  type: Documentation
  url: https://api.tongji.edu.cn/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.tongji.edu.cn/docs/interface
- group: auth
  href: https://artifacts.apis.io/tongji/authentication/tongji-open-platform-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tongji-open-platform-authentication.yml
- group: other
  href: https://artifacts.apis.io/tongji/identity-federation/tongji-identity-federation.yml
  title: ''
  type: IdentityFederation
  url: identity-federation/tongji-identity-federation.yml
- group: operate
  title: ''
  type: Support
  url: https://api.tongji.edu.cn/docs/intro/apply/contact_us
- group: start
  title: ''
  type: Onboarding
  url: https://api.tongji.edu.cn/docs/intro/apply/teacher_apply
- group: start
  title: ''
  type: Onboarding
  url: https://api.tongji.edu.cn/docs/intro/apply/student_apply
- group: auth
  href: https://artifacts.apis.io/tongji/security/tongji-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tongji-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/tongji-university/
- group: commercial
  href: https://artifacts.apis.io/tongji/plans/tongji-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tongji-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tongji/rate-limits/tongji-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tongji-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tongji/finops/tongji-finops.yml
  title: ''
  type: FinOps
  url: finops/tongji-finops.yml
- group: other
  href: https://artifacts.apis.io/tongji/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'Tongji University (同济大学) is a public research university in Shanghai, China, in the national Double First-Class programme and ranked around #192 in the QS World University Rankings. Unlike most of the university cohort, its programmable footprint is real and it is the university''s own engineering, not a vendor''s: the Tongji University Information Office operates an institutional Open Platform at api.tongji.edu.cn — on China Education and Research Network address space, behind a KrakenD gateway, with its own Keycloak authorization server — publishing roughly 234 documented interfaces across fifteen families covering personnel, student, teaching, research, campus-card, library, asset, procurement, education-data verification, AI and notification services. Its OpenID Connect discovery document is live and lists 491 named OAuth scopes, one per interface for most of the catalog. Thirteen reference-metadata interfaces are documented as requiring no authorization and were confirmed
  anonymously callable, returning live JSON code tables; everything else is gated behind a faculty or student application-and-approval process. The university also runs its own Shibboleth SAML 2.0 identity provider, registered into eduGAIN through CARSI, China''s national research-and-education identity federation. What it does not have is a published contract: no OpenAPI, Swagger, Postman collection, sitemap, robots.txt, llms.txt or changelog is served anywhere on the platform, all documentation is Chinese-only, and there is no institutional repository, OAI-PMH endpoint, open-data portal, DataCite or Crossref membership. Every OpenAPI in this repo is API Evangelist''s derivation from Tongji''s published documentation, not a Tongji artifact.'
examples:
- key_count: 7
  name: Tongji University V1 Metadata Asset Campus Gate Example
  slug: tongji-v1-metadata-asset-campus-gate-example
- key_count: 7
  name: Tongji University V1 Metadata Meeting Meeting Room Example
  slug: tongji-v1-metadata-meeting-meeting-room-example
- key_count: 7
  name: Tongji University V1 Metadata Teacher Send User Types Example
  slug: tongji-v1-metadata-teacher-send-user-types-example
- key_count: 7
  name: Tongji University V1 Metadata Teacher Status Example
  slug: tongji-v1-metadata-teacher-status-example
- key_count: 7
  name: Tongji University V1 Metadata Teacher Tech Job Code Example
  slug: tongji-v1-metadata-teacher-tech-job-code-example
- key_count: 7
  name: Tongji University V1 Metadata Teacher Tech Job Level Code Example
  slug: tongji-v1-metadata-teacher-tech-job-level-code-example
- key_count: 7
  name: Tongji University V1 Metadata Teacher Tech Level Of Workers Code Example
  slug: tongji-v1-metadata-teacher-tech-level-of-workers-code-example
- key_count: 7
  name: Tongji University V1 Metadata Teacher Title Code Example
  slug: tongji-v1-metadata-teacher-title-code-example
- key_count: 7
  name: Tongji University V1 Metadata Teacher Types Example
  slug: tongji-v1-metadata-teacher-types-example
- key_count: 7
  name: Tongji University V1 Metadata User Person Idcard Type Example
  slug: tongji-v1-metadata-user-person-idcard-type-example
- key_count: 7
  name: Tongji University V1 Metadata User Sex Code Example
  slug: tongji-v1-metadata-user-sex-code-example
- key_count: 7
  name: Tongji University V2 Metadata Student Accom Building Code Example
  slug: tongji-v2-metadata-student-accom-building-code-example
- key_count: 7
  name: Tongji University V2 Metadata Student Accom Region Code Example
  slug: tongji-v2-metadata-student-accom-region-code-example
finops:
- has_sources: true
  method: generated
  name: Tongji University Finops
  primary_unit: ''
  service_category: Education
  slug: tongji-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tongji.png
json_schemas:
- name: Tongji University Open Platform Response Envelope
  property_count: 3
  slug: tongji-open-platform-envelope
- name: Tongji University Open Platform Record Schemas
  property_count: 0
  slug: tongji-open-platform-records
- name: Tongji University Open Platform Reference Metadata Code Table
  property_count: 3
  slug: tongji-reference-metadata-code-table
jsonld:
- class_count: 8
  name: Tongji Context
  property_count: 5
  slug: tongji-context
layout: provider
modified: '2026-09-01'
name: Tongji University
nav: Providers
network: true
overview: 'Tongji University is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including AI Services API, Assets and Procurement API, Education Data Verification API, and 5 more. Tagged areas include University, Higher Education, Education, China, and Shanghai.


  The Tongji University catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Tongji University''s developer surface includes authentication, documentation, API reference, support, and 25 more developer resources.'
plans:
- name: Tongji University Plans Pricing
  plan_count: 2
  slug: tongji-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: Tongji University Rate Limits
  slug: tongji-rate-limits
rules:
- authorship: derived
  effective_rule_count: 0
  extends: []
  name: Tongji University — open platform rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: tongji-open-platform-rules
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Tongji University API Rules
  rule_count: 75
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 7
  slug: tongji-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 18.4
      score: 13.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.46
  coverage:
    artifact_dirs: 30
    catalog_earned: 80.0
    catalog_earned_first_party: 25.0
    catalog_gap: 35.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.8
  facets:
    access_clarity: 17.0
    contract_governance: 33.3
    contract_quality: 32.0
    developer_ergonomics: 43.6
    discoverability: 71.4
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 30.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 13
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tongji/tongji-2026-06-20T195456.png
security:
- kind: authentication
  name: Tongji University Authentication
  slug: tongji-authentication
  summary_line: 2 schemes
- kind: authentication
  name: Tongji University Open Platform Authentication
  slug: tongji-open-platform-authentication
  summary_line: none/oauth2/openid-connect/bearer · 4 schemes
- kind: domain-security
  name: Tongji University Domain Security
  slug: tongji-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: tongji-education-data-verification
  slug: tongji-education-data-verification
  url: https://artifacts.apis.io/tongji/skills/tongji-education-data-verification.md
- name: tongji-submit-and-fetch-ai-task
  slug: tongji-submit-and-fetch-ai-task
  url: https://artifacts.apis.io/tongji/skills/tongji-submit-and-fetch-ai-task.md
slug: tongji
tags:
- University
- Higher Education
- Education
- China
- Shanghai
- Double First-Class
- Open Platform
- Campus Data
- Identity Federation
- Research Data
- Library
- Course Catalog
- Reference Data
website: https://www.tongji.edu.cn/
---
