---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Veremark Agentic Access
  operation_count: 37
  slug: veremark-agentic-access
  summary_line: 37 operations · 19 acting
api_count: 2
apis:
- baseURL: https://api.veremark.com/external/v1
  baseurl_source: declared
  description: The candidate API from Veremark, for candidate.
  name: Veremark Candidate API
  slug: veremark-candidate-api
- baseURL: https://api.veremark.com/external/v1
  baseurl_source: declared
  description: The check API from Veremark, for check.
  name: Veremark Check API
  slug: veremark-check-api
- baseURL: https://api.veremark.com/external/v1
  baseurl_source: declared
  description: The company API from Veremark, for company.
  name: Veremark Company API
  slug: veremark-company-api
- baseURL: https://api.veremark.com/external/v1
  baseurl_source: declared
  description: The companysetting API from Veremark, for companysetting.
  name: Veremark Companysetting API
  slug: veremark-companysetting-api
- baseURL: https://api.veremark.com/external/v1
  baseurl_source: declared
  description: The criteria API from Veremark, for criteria.
  name: Veremark Criteria API
  slug: veremark-criteria-api
- baseURL: https://api.veremark.com/external/v1
  baseurl_source: declared
  description: The docs API from Veremark, for docs.
  name: Veremark Docs API
  slug: veremark-docs-api
- baseURL: https://api.veremark.com/external/v1
  baseurl_source: declared
  description: The document API from Veremark, for document.
  name: Veremark Document API
  slug: veremark-document-api
- baseURL: https://api.veremark.com/external/v1
  baseurl_source: declared
  description: The request API from Veremark, for request.
  name: Veremark Request API
  slug: veremark-request-api
- baseURL: https://api.veremark.com/external/v1
  baseurl_source: declared
  description: The restricted API from Veremark, for restricted.
  name: Veremark Restricted API
  slug: veremark-restricted-api
- baseURL: https://api.veremark.com/external/v1
  baseurl_source: declared
  description: The user API from Veremark, for user.
  name: Veremark User API
  slug: veremark-user-api
- baseURL: https://api.veremark.com/external/v1
  baseurl_source: declared
  description: The webhooks API from Veremark, for webhooks.
  name: Veremark Webhooks API
  slug: veremark-webhooks-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/veremark/agentic-access/veremark-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/veremark-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/veremark/plans/veremark-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veremark-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/veremark/rules/veremark-rules.yml
  title: ''
  type: Spectral
  url: rules/veremark-rules.yml
- group: design
  href: https://artifacts.apis.io/veremark/json-ld/veremark-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/veremark-context.jsonld
- group: design
  href: https://artifacts.apis.io/veremark/vocabulary/veremark-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/veremark-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/veremark/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/veremark/data-model/veremark-data-model.yml
  title: ''
  type: DataModel
  url: data-model/veremark-data-model.yml
- group: design
  href: https://artifacts.apis.io/veremark/conventions/veremark-conventions.yml
  title: ''
  type: Conventions
  url: conventions/veremark-conventions.yml
- group: start
  href: https://artifacts.apis.io/veremark/sandbox/veremark-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/veremark-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/veremark/authentication/veremark-authentication.yml
  title: ''
  type: Authentication
  url: authentication/veremark-authentication.yml
- group: operate
  href: https://artifacts.apis.io/veremark/lifecycle/veremark-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/veremark-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/veremark/lifecycle/veremark-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/veremark-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/veremark/errors/veremark-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/veremark-problem-types.yml
- group: design
  href: https://artifacts.apis.io/veremark/conformance/veremark-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veremark-conformance.yml
- group: other
  href: https://artifacts.apis.io/veremark/overlays/veremark-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/veremark-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/veremark/hosts/veremark-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/veremark-hosts.yml
- group: build
  href: https://artifacts.apis.io/veremark/integrations/veremark-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/veremark-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/veremark/vendors/veremark-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/veremark-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.veremark.com/
- group: auth
  href: https://artifacts.apis.io/veremark/security/veremark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veremark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.veremark.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.veremark.com/external/v1/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.veremark.com/external/v1/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.veremark.com/getting-started-with-the-veremark-api
- group: start
  title: ''
  type: Portal
  url: https://www.veremark.com/products/verelink-api
- group: operate
  title: ''
  type: Support
  url: https://help.veremark.com/
- group: company
  title: ''
  type: Blog
  url: https://www.veremark.com/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.veremark.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.veremark.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.veremark.com/legal/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.veremark.com/contact
- group: company
  title: ''
  type: Partners
  url: https://www.veremark.com/partners
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/veremark/
created: '2026-12-24'
description: Veremark (Veremark Ltd, UK registered company 11681510) provides fast, compliant pre-employment background screening software, covering criminal record, right to work, identity, employment history, education, reference, social media, adverse financial and civil checks across many countries, plus continuous rescreening, the Verepass reusable candidate credential, and ATS/HRIS integrations. Its Verelink API is a RESTful API for plugging Veremark background screening into existing hiring workflows.
image: https://cdn.prod.website-files.com/63f46c1b2a45bbaf7fb7d1e6/68a87dcfe0deed89a9d87997_homepage-opengraph.webp
json_schemas:
- name: CheckExternal
  property_count: 4
  slug: veremark-check-external
- name: CriteriaExtended
  property_count: 4
  slug: veremark-criteria-extended
- name: Criteria
  property_count: 5
  slug: veremark-criteria
- name: DBSRole
  property_count: 4
  slug: veremark-dbsrole
- name: DocumentUploadExternal
  property_count: 7
  slug: veremark-document-upload-external
- name: Request
  property_count: 17
  slug: veremark-request
jsonld:
- class_count: 15
  name: Veremark Context
  property_count: 46
  slug: veremark-context
layout: provider
modified: '2026-12-24'
name: Veremark
nav: Providers
network: true
overview: 'Veremark publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Candidate API, Check API, Company API, and 8 more. Tagged areas include Company, Background Checks, Pre-Employment Screening, Human Resources, and Hiring.


  The Veremark catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Veremark''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, developer portal, support, and 26 more developer resources.'
plans:
- name: Veremark Plans Pricing
  plan_count: 6
  slug: veremark-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Veremark Rate Limits
  slug: veremark-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Veremark API Rules
  rule_count: 48
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 2
  slug: veremark-rules
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 18.8
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.32
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 63.7
    developer_ergonomics: 64.5
    discoverability: 66.1
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Veremark Authentication
  slug: veremark-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Veremark Domain Security
  slug: veremark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: candidate-documents
  slug: veremark-candidate-documents
  url: https://artifacts.apis.io/veremark/skills/veremark-candidate-documents.md
- name: veremark-create-and-fetch-request
  slug: veremark-create-and-fetch-request
  url: https://artifacts.apis.io/veremark/skills/veremark-create-and-fetch-request.md
- name: manage-users
  slug: veremark-manage-users
  url: https://artifacts.apis.io/veremark/skills/veremark-manage-users.md
- name: run-background-check
  slug: veremark-run-background-check
  url: https://artifacts.apis.io/veremark/skills/veremark-run-background-check.md
slug: veremark
tags:
- Company
- Background Checks
- Pre-Employment Screening
- Human Resources
- Hiring
- Identity Verification
- Compliance
website: https://www.veremark.com/
---
