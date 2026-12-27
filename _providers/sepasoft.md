---
access_model:
  confidence: high
  label: Commercial
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://www.sepasoft.com/pricing-mes/
  - https://www.sepasoft.com/pricing-sepaiq/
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 11.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The REST and SOAP surface the Sepasoft Web Services module exposes. Endpoints are authored by the operator in the Ignition Designer and served from the customer's own Ignition Gateway, mounted beneath
  name: Sepasoft Web Services
  slug: sepasoft
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/sepasoft/finops/sepasoft-finops.yml
  title: ''
  type: FinOps
  url: finops/sepasoft-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.sepasoft.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sepasoft.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sepasoft.com/articles/user-manual/web-services
- group: start
  title: ''
  type: GettingStarted
  url: https://www.sepasoft.com/learn/
- group: operate
  title: ''
  type: Support
  url: https://www.sepasoft.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.sepasoft.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sepasoft.com/pricing-mes/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sepasoft.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sepasoft.com/privacy-policy/
- group: operate
  href: https://artifacts.apis.io/sepasoft/changelog/sepasoft-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sepasoft-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.sepasoft.com/articles/release-notes-publication/service-pack-release-notes
- group: design
  href: https://artifacts.apis.io/sepasoft/lifecycle/sepasoft-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sepasoft-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/sepasoft/authentication/sepasoft-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sepasoft-authentication.yml
- group: design
  href: https://artifacts.apis.io/sepasoft/conventions/sepasoft-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sepasoft-conventions.yml
- group: design
  href: https://artifacts.apis.io/sepasoft/errors/sepasoft-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sepasoft-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sepasoft/conformance/sepasoft-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sepasoft-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sepasoft/security/sepasoft-trust-center.yml
  title: ''
  type: Compliance
  url: security/sepasoft-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sepasoft/security/sepasoft-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sepasoft-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sepasoft/security/sepasoft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sepasoft-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sepasoft/plans/sepasoft-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sepasoft-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sepasoft/rate-limits/sepasoft-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sepasoft-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/sepasoft/packages/sepasoft-packages.yml
  title: ''
  type: Packages
  url: packages/sepasoft-packages.yml
- group: agent
  href: https://artifacts.apis.io/sepasoft/llms/sepasoft-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sepasoft-llms.txt
- group: design
  href: https://artifacts.apis.io/sepasoft/vocabulary/sepasoft-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sepasoft-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/sepasoft/terms/sepasoft-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sepasoft-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sepasoft/privacy/sepasoft-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sepasoft-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sepasoft/eligibility/sepasoft-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sepasoft-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sepasoft/data-license/sepasoft-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sepasoft-data-license.yml
created: '2025-03-01'
description: Sepasoft builds Manufacturing Execution System (MES) software delivered as modules for the Inductive Automation Ignition platform, used to control, track and document the transformation of raw materials into finished goods in real time. The suite spans OEE and downtime tracking, track and trace, ISA-88 batch procedure control, statistical process control, settings and changeover, document management, and ERP integration through the Business Connector (B2MML / ISA-95) and an SAP interface, alongside SepaIQ for analytics, machine learning and LLM features. Its integration surface is the Web Services module, which turns a customer's own Ignition Gateway into a REST and SOAP provider and consumer rather than a hosted API Sepasoft operates.
finops:
- has_sources: true
  method: derived
  name: Sepasoft Finops
  primary_unit: physical production site license
  service_category: ''
  slug: sepasoft-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sepasoft.png
jsonld:
- class_count: 19
  name: Sepasoft Context
  property_count: 19
  slug: sepasoft-context
layout: provider
modified: '2026-08-27'
name: Sepasoft
nav: Providers
network: true
overview: 'Sepasoft is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Manufacturing, Manufacturing Execution System, Industrial Automation, OEE, and Track and Trace.


  The Sepasoft catalog on APIs.io includes 1 JSON-LD context.


  Sepasoft''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, changelog, and 22 more developer resources.'
plans:
- name: Sepasoft Plans Pricing
  plan_count: 13
  slug: sepasoft-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Sepasoft Rate Limits
  slug: sepasoft-rate-limits
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 43.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.3
  coverage:
    artifact_dirs: 26
    catalog_earned: 75.5
    catalog_earned_first_party: 20.0
    catalog_gap: 39.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 13.6
    contract_quality: 17.5
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 45.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sepasoft/sepasoft-2026-09-02T154933.png
security:
- kind: authentication
  name: Sepasoft Authentication
  slug: sepasoft-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Sepasoft Domain Security
  slug: sepasoft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sepasoft Trust Center
  slug: sepasoft-trust-center
  summary_line: SOC 2, ISO 27001
slug: sepasoft
tags:
- Manufacturing
- Manufacturing Execution System
- Industrial Automation
- OEE
- Track and Trace
- Batch Processing
- Statistical Process Control
- ERP Integration
- ISA-95
- Ignition
website: https://www.sepasoft.com/
---
