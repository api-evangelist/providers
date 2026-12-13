---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 57
  human_in_the_loop: 0
  name: Dotfile Agentic Access
  operation_count: 100
  slug: dotfile-agentic-access
  summary_line: 100 operations · 57 acting
api_count: 27
apis:
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Activities API from Dotfile — 1 operation(s) for activities.
  name: Dotfile Activities API
  slug: dotfile-activities-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The AML check API from Dotfile — 5 operation(s) for aml check.
  name: Dotfile AML check API
  slug: dotfile-aml-check-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Cases API from Dotfile — 10 operation(s) for cases.
  name: Dotfile Cases API
  slug: dotfile-cases-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Checks API from Dotfile — 2 operation(s) for checks.
  name: Dotfile Checks API
  slug: dotfile-checks-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Client portal API from Dotfile — 3 operation(s) for client portal.
  name: Dotfile Client portal API
  slug: dotfile-client-portal-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Companies API from Dotfile — 4 operation(s) for companies.
  name: Dotfile Companies API
  slug: dotfile-companies-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Company data API from Dotfile — 6 operation(s) for company data.
  name: Dotfile Company data API
  slug: dotfile-company-data-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Company Monitoring check API from Dotfile — 1 operation(s) for company monitoring check.
  name: Dotfile Company Monitoring check API
  slug: dotfile-company-monitoring-check-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Custom properties API from Dotfile — 2 operation(s) for custom properties.
  name: Dotfile Custom properties API
  slug: dotfile-custom-properties-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Document check API from Dotfile — 6 operation(s) for document check.
  name: Dotfile Document check API
  slug: dotfile-document-check-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The eKYC check API from Dotfile — 3 operation(s) for ekyc check.
  name: Dotfile eKYC check API
  slug: dotfile-ekyc-check-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Electronic Signature check API from Dotfile — 3 operation(s) for electronic signature check.
  name: Dotfile Electronic Signature check API
  slug: dotfile-electronic-signature-check-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Files API from Dotfile — 2 operation(s) for files.
  name: Dotfile Files API
  slug: dotfile-files-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Fraud database check API from Dotfile — 3 operation(s) for fraud database check.
  name: Dotfile Fraud database check API
  slug: dotfile-fraud-database-check-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The ID Document check API from Dotfile — 4 operation(s) for id document check.
  name: Dotfile ID Document check API
  slug: dotfile-id-document-check-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The ID Verification check API from Dotfile — 4 operation(s) for id verification check.
  name: Dotfile ID Verification check API
  slug: dotfile-id-verification-check-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Individuals API from Dotfile — 3 operation(s) for individuals.
  name: Dotfile Individuals API
  slug: dotfile-individuals-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Notes API from Dotfile — 2 operation(s) for notes.
  name: Dotfile Notes API
  slug: dotfile-notes-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Online Reputation check API from Dotfile — 3 operation(s) for online reputation check.
  name: Dotfile Online Reputation check API
  slug: dotfile-online-reputation-check-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Ping API from Dotfile — 1 operation(s) for ping.
  name: Dotfile Ping API
  slug: dotfile-ping-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Routines API from Dotfile — 1 operation(s) for routines.
  name: Dotfile Routines API
  slug: dotfile-routines-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Tables API from Dotfile — 2 operation(s) for tables.
  name: Dotfile Tables API
  slug: dotfile-tables-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Tags API from Dotfile — 3 operation(s) for tags.
  name: Dotfile Tags API
  slug: dotfile-tags-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Templates API from Dotfile — 3 operation(s) for templates.
  name: Dotfile Templates API
  slug: dotfile-templates-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Users API from Dotfile — 2 operation(s) for users.
  name: Dotfile Users API
  slug: dotfile-users-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Webhooks API from Dotfile — 3 operation(s) for webhooks.
  name: Dotfile Webhooks API
  slug: dotfile-webhooks-api
artifact_total: 39
asyncapis:
- description: ''
  name: Dotfile Webhooks
  slug: dotfile-webhooks
common:
- group: other
  href: https://artifacts.apis.io/dotfile/capabilities/dotfile-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/dotfile-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.dotfile.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dotfile.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dotfile.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dotfile.com/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dotfile.com/docs/quick-start
- group: operate
  title: ''
  type: Support
  url: https://docs.dotfile.com/reference/getting-help
- group: company
  title: ''
  type: Blog
  url: https://www.dotfile.com/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DotfileTech
- group: start
  title: ''
  type: Login
  url: https://app.dotfile.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dotfile.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dotfile.com/privacy
- group: agent
  href: https://artifacts.apis.io/dotfile/llms/dotfile-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dotfile-llms.txt
- group: agent
  href: https://artifacts.apis.io/dotfile/well-known/dotfile-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dotfile-well-known.yml
- group: other
  href: https://artifacts.apis.io/dotfile/well-known/dotfile-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/dotfile-api-catalog.json
- group: auth
  href: https://artifacts.apis.io/dotfile/authentication/dotfile-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dotfile-authentication.yml
- group: design
  href: https://artifacts.apis.io/dotfile/conventions/dotfile-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dotfile-conventions.yml
- group: design
  href: https://artifacts.apis.io/dotfile/errors/dotfile-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dotfile-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dotfile/data-model/dotfile-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dotfile-data-model.yml
- group: design
  href: https://artifacts.apis.io/dotfile/lifecycle/dotfile-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dotfile-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dotfile.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.dotfile.com/reference/api-release-changes
- group: operate
  href: https://artifacts.apis.io/dotfile/changelog/dotfile-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dotfile-changelog.yml
- group: operate
  href: https://artifacts.apis.io/dotfile/rate-limits/dotfile-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dotfile-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dotfile/plans/dotfile-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dotfile-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dotfile/conformance/dotfile-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dotfile-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.dotfile.com/
- group: auth
  href: https://artifacts.apis.io/dotfile/security/dotfile-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dotfile-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dotfile/security/dotfile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dotfile-domain-security.yml
- group: design
  href: https://artifacts.apis.io/dotfile/asyncapi/dotfile-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dotfile-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/dotfile/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/dotfile/overlays/dotfile-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dotfile-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/dotfile/components/dotfile-components.yml
  title: ''
  type: Components
  url: components/dotfile-components.yml
- group: agent
  href: https://artifacts.apis.io/dotfile/agentic-access/dotfile-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dotfile-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/dotfile/terms/dotfile-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dotfile-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dotfile/privacy/dotfile-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dotfile-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/dotfile/deprecation/dotfile-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/dotfile-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/dotfile/compliance/dotfile-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dotfile-compliance.yml
- group: docs
  href: https://artifacts.apis.io/dotfile/ai-preferences/dotfile-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dotfile-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dotfile/data-license/dotfile-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dotfile-data-license.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/dotfiletech/dotfile-plugin
created: '2026-08-17'
description: 'Dotfile is a French (Paris-based) end-to-end business verification platform that automates KYB, KYC and AML compliance for regulated and high-growth companies. A single REST API and a case-management console act on the same data: a case holds the companies and individuals under verification, the checks run on them, and the decision that closes it. Nine check types are exposed — document, id_document, id_verification, ekyc, aml, company_monitoring, electronic_signature, fraud_database and online_reputation — alongside company-data search and fetch against official registries, document ordering, risk scoring, periodic review, templates, tables, custom properties, white-label client portals, tags, activities and an autonomous "Autonomy" agent routine trigger. The API is 100 operations over 82 paths, keyed with an X-DOTFILE-API-KEY header, and reports check outcomes asynchronously through 46 subscribable webhook events.'
finops:
- has_sources: true
  method: derived
  name: Dotfile Finops
  primary_unit: ''
  service_category: ''
  slug: dotfile-finops
  template: true
image: https://cdn.sanity.io/images/cfd7mhkz/production/be810f412f56503cdfcd6aa0e33debc99b73f00b-14528x7688.png?rect=0,31,14528,7627&w=1200&h=630
layout: provider
modified: '2026-08-17'
name: Dotfile
nav: Providers
network: true
overview: 'Dotfile publishes 27 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Activities API, AML check API, Cases API, and 23 more. Tagged areas include KYB, KYC, AML, Business Verification, and Identity Verification.


  The Dotfile catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Dotfile''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, changelog, and 34 more developer resources.'
plans:
- name: Dotfile Plans Pricing
  plan_count: 0
  slug: dotfile-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Dotfile Rate Limits
  slug: dotfile-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Dotfile API Rules
  rule_count: 60
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 10
  slug: dotfile-rules
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 57.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.88
  coverage:
    artifact_dirs: 41
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 66.1
    developer_ergonomics: 57.6
    discoverability: 78.6
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 60.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 26
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/dotfile/dotfile-2026-09-02T145309.png
security:
- kind: authentication
  name: Dotfile Authentication
  slug: dotfile-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Dotfile Domain Security
  slug: dotfile-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Dotfile Trust Center
  slug: dotfile-trust-center
  summary_line: SOC 2, GDPR
skill_count: 4
skills:
- name: Consume Dotfile webhooks and drive check review
  slug: dotfile-handle-check-review-webhooks
- name: Search registries and order company documents on Dotfile
  slug: dotfile-order-company-data-and-documents
- name: Run a KYB verification on Dotfile
  slug: dotfile-run-kyb-verification
- name: Run a KYC verification on Dotfile
  slug: dotfile-run-kyc-verification
slug: dotfile
tags:
- KYB
- KYC
- AML
- Business Verification
- Identity Verification
- Compliance
- RegTech
- Onboarding
- Sanctions Screening
- Document Verification
- Fraud Prevention
- Company Data
- Beneficial Ownership
- Case Management
- E-Signature
- Webhook
website: https://www.dotfile.com/
---
