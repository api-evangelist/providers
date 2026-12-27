---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Anatomy Agentic Access
  operation_count: 43
  slug: anatomy-agentic-access
  summary_line: 43 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.anatomy.com
  baseurl_source: declared
  description: The Authentication API from Anatomy, for authentication.
  name: Anatomy Authentication API
  slug: anatomy-authentication-api
- baseURL: https://api.anatomy.com
  baseurl_source: declared
  description: The Bank Applications API from Anatomy, for bank applications.
  name: Anatomy Bank Applications API
  slug: anatomy-bank-applications-api
- baseURL: https://api.anatomy.com
  baseurl_source: declared
  description: The Businesses API from Anatomy, for businesses.
  name: Anatomy Businesses API
  slug: anatomy-businesses-api
- baseURL: https://api.anatomy.com
  baseurl_source: declared
  description: The Checks API from Anatomy, for checks.
  name: Anatomy Checks API
  slug: anatomy-checks-api
- baseURL: https://api.anatomy.com
  baseurl_source: declared
  description: The Deposits API from Anatomy, for deposits.
  name: Anatomy Deposits API
  slug: anatomy-deposits-api
- baseURL: https://api.anatomy.com
  baseurl_source: declared
  description: The Document Sets API from Anatomy, for document sets.
  name: Anatomy Document Sets API
  slug: anatomy-document-sets-api
- baseURL: https://api.anatomy.com
  baseurl_source: declared
  description: The Documents API from Anatomy, for documents.
  name: Anatomy Documents API
  slug: anatomy-documents-api
- baseURL: https://api.anatomy.com
  baseurl_source: declared
  description: The Patient payments API from Anatomy, for patient payments.
  name: Anatomy Patient payments API
  slug: anatomy-patient-payments-api
- baseURL: https://api.anatomy.com
  baseurl_source: declared
  description: The Received payments API from Anatomy, for received payments.
  name: Anatomy Received payments API
  slug: anatomy-received-payments-api
- baseURL: https://api.anatomy.com
  baseurl_source: declared
  description: The Remit claims API from Anatomy, for remit claims.
  name: Anatomy Remit claims API
  slug: anatomy-remit-claims-api
- baseURL: https://api.anatomy.com
  baseurl_source: declared
  description: The Remits API from Anatomy, for remits.
  name: Anatomy Remits API
  slug: anatomy-remits-api
- baseURL: https://api.anatomy.com
  baseurl_source: declared
  description: The Tasks API from Anatomy, for tasks.
  name: Anatomy Tasks API
  slug: anatomy-tasks-api
- baseURL: https://api.anatomy.com
  baseurl_source: declared
  description: The Users API from Anatomy, for users.
  name: Anatomy Users API
  slug: anatomy-users-api
- baseURL: https://api.anatomy.com
  baseurl_source: declared
  description: The Webhooks API from Anatomy, for webhooks.
  name: Anatomy Webhooks API
  slug: anatomy-webhooks-api
artifact_total: 33
common:
- group: agent
  href: https://artifacts.apis.io/anatomy/agentic-access/anatomy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anatomy-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/anatomy/rate-limits/anatomy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anatomy-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/anatomy/rules/anatomy-rules.yml
  title: ''
  type: Spectral
  url: rules/anatomy-rules.yml
- group: design
  href: https://artifacts.apis.io/anatomy/json-ld/anatomy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anatomy-context.jsonld
- group: design
  href: https://artifacts.apis.io/anatomy/vocabulary/anatomy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anatomy-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/anatomy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/anatomy/data-model/anatomy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anatomy-data-model.yml
- group: design
  href: https://artifacts.apis.io/anatomy/conventions/anatomy-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/anatomy-conventions.yml
- group: design
  href: https://artifacts.apis.io/anatomy/conventions/anatomy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anatomy-conventions.yml
- group: auth
  href: https://artifacts.apis.io/anatomy/scopes/anatomy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/anatomy-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.anatomy.com/
- group: design
  href: https://artifacts.apis.io/anatomy/lifecycle/anatomy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/anatomy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/anatomy/errors/anatomy-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/anatomy-error-codes.yml
- group: design
  href: https://artifacts.apis.io/anatomy/errors/anatomy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anatomy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anatomy/conformance/anatomy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anatomy-conformance.yml
- group: other
  href: https://artifacts.apis.io/anatomy/overlays/anatomy-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/anatomy-agent-overlay.yaml
- group: other
  href: https://artifacts.apis.io/anatomy/hosts/anatomy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anatomy-hosts.yml
- group: build
  href: https://artifacts.apis.io/anatomy/integrations/anatomy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/anatomy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/anatomy/vendors/anatomy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anatomy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/anatomy/authentication/anatomy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anatomy-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.anatomy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.anatomy.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.anatomy.com/guides/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.anatomy.com/reference
- group: company
  title: ''
  type: Blog
  url: https://www.anatomy.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.anatomy.com/contact
- group: build
  title: ''
  type: Integrations
  url: https://www.anatomy.com/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/anatomyfinancial/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anatomy.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anatomy.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/anatomy/security/anatomy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anatomy-domain-security.yml
created: '2026-12-09'
description: Anatomy (Anatomy Financial, Inc.) is a healthcare financial technology company that automates the financial back office for medical and dental practices, MSOs/DSOs, billing and revenue cycle management companies, and digital health providers. It brings claims, banking and accounting data together, with products for EOB conversion, smart reconciliation and a healthcare lockbox, and publishes the Anatomy Platform API, a REST API secured with OAuth 2.0 client credentials and scoped API keys. Backed by Lightspeed Venture Partners.
image: https://cdn.prod.website-files.com/64ef8883688e3ba2cc344fd4/65bd4d4e062a575bc527fc1c_Social%20Graph%20-%20Home.png
json_schemas:
- name: Check
  property_count: 12
  slug: anatomy-check
- name: Deposit
  property_count: 22
  slug: anatomy-deposit
- name: DocumentSet
  property_count: 11
  slug: anatomy-document-set
- name: PatientPayment
  property_count: 15
  slug: anatomy-patient-payment
- name: ReceivedPayment
  property_count: 25
  slug: anatomy-received-payment
- name: Remit
  property_count: 27
  slug: anatomy-remit
jsonld:
- class_count: 56
  name: Anatomy Context
  property_count: 186
  slug: anatomy-context
layout: provider
modified: '2026-12-09'
name: Anatomy
nav: Providers
network: true
overview: 'Anatomy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Authentication API, Bank Applications API, Businesses API, and 11 more. Tagged areas include Company, Healthcare, Fintech, Revenue Cycle Management, and Reconciliation.


  The Anatomy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Anatomy''s developer surface includes authentication, documentation, getting-started guide, API reference, engineering blog, support, and 25 more developer resources.'
plans:
- name: Anatomy Plans Pricing
  plan_count: 0
  slug: anatomy-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 43
  name: Anatomy Rate Limits
  slug: anatomy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Anatomy API Rules
  rule_count: 55
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 12
  slug: anatomy-rules
scopes:
- name: Anatomy Scopes
  scope_count: 22
  slug: anatomy-scopes
  summary_line: 22 scopes
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 12.1
      score: 26.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.7
  coverage:
    artifact_dirs: 26
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 72.3
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 42.9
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
      marker_coverage: 100.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Anatomy Authentication
  slug: anatomy-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Anatomy Domain Security
  slug: anatomy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: anatomy-onboard-business
  slug: anatomy-onboard-business
  url: https://artifacts.apis.io/anatomy/skills/anatomy-onboard-business.md
- name: anatomy-post-remits
  slug: anatomy-post-remits
  url: https://artifacts.apis.io/anatomy/skills/anatomy-post-remits.md
- name: anatomy-reconcile-received-payments
  slug: anatomy-reconcile-received-payments
  url: https://artifacts.apis.io/anatomy/skills/anatomy-reconcile-received-payments.md
- name: anatomy-upload-document-set
  slug: anatomy-upload-document-set
  url: https://artifacts.apis.io/anatomy/skills/anatomy-upload-document-set.md
- name: anatomy-work-open-tasks
  slug: anatomy-work-open-tasks
  url: https://artifacts.apis.io/anatomy/skills/anatomy-work-open-tasks.md
slug: anatomy
tags:
- Company
- Healthcare
- Fintech
- Revenue Cycle Management
- Reconciliation
- Payments
- Medical Billing
website: https://www.anatomy.com/
---
