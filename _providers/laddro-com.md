---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    pagination_ratio: paginated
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
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Laddro Agentic Access
  operation_count: 15
  slug: laddro-com-agentic-access
  summary_line: 15 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.laddro.com
  baseurl_source: declared
  description: Generate a cover letter from your resume and a job description.
  name: Laddro Cover Letters API
  slug: laddro-com-cover-letters-api
- baseURL: https://api.laddro.com
  baseurl_source: declared
  description: Export a resume as PDF.
  name: Laddro Export API
  slug: laddro-com-export-api
- baseURL: https://api.laddro.com
  baseurl_source: declared
  description: List, get, create from PDF, and render resumes with different template settings.
  name: Laddro Resumes API
  slug: laddro-com-resumes-api
- baseURL: https://api.laddro.com
  baseurl_source: declared
  description: Tailor a resume for a specific job posting. Rewrites content to match the job description.
  name: Laddro Tailor API
  slug: laddro-com-tailor-api
- baseURL: https://api.laddro.com
  baseurl_source: declared
  description: Browse resume templates, color schemes, and fonts. No authentication required.
  name: Laddro Templates API
  slug: laddro-com-templates-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/laddro-com/agentic-access/laddro-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/laddro-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/laddro-com/rate-limits/laddro-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/laddro-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/laddro-com/plans/laddro-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/laddro-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/laddro-com/rules/laddro-com-rules.yml
  title: ''
  type: Spectral
  url: rules/laddro-com-rules.yml
- group: design
  href: https://artifacts.apis.io/laddro-com/json-ld/laddro-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/laddro-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/laddro-com/vocabulary/laddro-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/laddro-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/laddro-com/data-model/laddro-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/laddro-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/laddro-com/authentication/laddro-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/laddro-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/laddro-com/errors/laddro-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/laddro-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/laddro-com/conformance/laddro-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/laddro-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/laddro-com/llms/laddro-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/laddro-com-llms.txt
- group: other
  href: https://artifacts.apis.io/laddro-com/hosts/laddro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/laddro-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/laddro-com/vendors/laddro-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/laddro-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/laddro-com/packages/laddro-com-packages.yml
  title: ''
  type: SDKs
  url: packages/laddro-com-packages.yml
- group: build
  href: https://artifacts.apis.io/laddro-com/packages/laddro-com-packages.yml
  title: ''
  type: Packages
  url: packages/laddro-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.laddro.com/en/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.laddro.com/en/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.laddro.com/en/pricing
- group: start
  title: ''
  type: Login
  url: https://www.laddro.com/en/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/laddro-app
- group: company
  title: ''
  type: Blog
  url: https://www.laddro.com/en/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.laddro.com/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.laddro.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.laddro.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.laddro.com\
- group: auth
  href: https://artifacts.apis.io/laddro-com/security/laddro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laddro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://laddro.com/
created: '2026-11-14'
description: Laddro Digital UG provides a comprehensive online resume builder and career toolkit. Users can create and style CVs, generate tailored cover letters, rewrite resumes for specific jobs, and access AI‑powered resume reviews with scoring. Additional features include a job‑application tracker, LinkedIn profile optimizer, salary benchmark tools, and various templates. All data is stored encrypted in the EU, GDPR‑compliant, and users can delete their accounts permanently. The service is free to start with optional paid plans for advanced features.
image: https://www.laddro.com/api/og/invite?accent=laddro-blue
json_schemas:
- name: CoverLetterRequest
  property_count: 12
  slug: laddro-com-cover-letter-request
- name: ExportRequest
  property_count: 11
  slug: laddro-com-export-request
- name: ResumeSummary
  property_count: 6
  slug: laddro-com-resume-summary
- name: TailorRequest
  property_count: 14
  slug: laddro-com-tailor-request
- name: TemplateDetail
  property_count: 8
  slug: laddro-com-template-detail
- name: Template
  property_count: 6
  slug: laddro-com-template
jsonld:
- class_count: 7
  name: Laddro Com Context
  property_count: 32
  slug: laddro-com-context
layout: provider
modified: '2026-11-14'
name: Laddro
nav: Providers
network: true
overview: 'Laddro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Cover Letters API, Export API, Resumes API, and 2 more. Tagged areas include Resume Builder, Career Toolkit, Artificial Intelligence, GDPR, and Free.


  The Laddro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Laddro''s developer surface includes authentication, pricing, engineering blog, API reference, getting-started guide, documentation, and 21 more developer resources.'
plans:
- name: Laddro Plans Pricing
  plan_count: 4
  slug: laddro-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Laddro Rate Limits
  slug: laddro-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Laddro API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 1
  slug: laddro-com-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.61
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.9
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/laddro-com/laddro-com-2026-12-08T223824.png
security:
- kind: authentication
  name: Laddro Authentication
  slug: laddro-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Laddro Domain Security
  slug: laddro-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: laddro-com
tags:
- Resume Builder
- Career Toolkit
- Artificial Intelligence
- GDPR
- Free
- Paid Plans
website: https://laddro.com/
---
