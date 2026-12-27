---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: Open Dental Agentic Access
  operation_count: 68
  slug: opendental-agentic-access
  summary_line: 68 operations · 37 acting
api_count: 1
apis:
- baseURL: https://api.opendental.com/api/v1
  baseurl_source: declared
  description: MODELED. Adjustments and payment splits on the patient ledger.
  name: Open Dental Accounts & Ledger API
  slug: opendental-accounts-ledger-api
- baseURL: https://api.opendental.com/api/v1
  baseurl_source: declared
  description: CONFIRMED. Scheduling, slots, and WebSched.
  name: Open Dental Appointments API
  slug: opendental-appointments-api
- baseURL: https://api.opendental.com/api/v1
  baseurl_source: declared
  description: CONFIRMED. Insurance claims and claim workflow.
  name: Open Dental Claims API
  slug: opendental-claims-api
- baseURL: https://api.opendental.com/api/v1
  baseurl_source: declared
  description: MODELED. Files and images attached to a patient.
  name: Open Dental Documents API
  slug: opendental-documents-api
- baseURL: https://api.opendental.com/api/v1
  baseurl_source: declared
  description: MODELED. Procedure fees and fee schedules.
  name: Open Dental Fees & Fee Schedules API
  slug: opendental-fees-fee-schedules-api
- baseURL: https://api.opendental.com/api/v1
  baseurl_source: declared
  description: MODELED. Medication catalog, patient meds, and prescriptions.
  name: Open Dental Medications & Prescriptions API
  slug: opendental-medications-prescriptions-api
- baseURL: https://api.opendental.com/api/v1
  baseurl_source: declared
  description: CONFIRMED. Patient demographic records.
  name: Open Dental Patients API
  slug: opendental-patients-api
- baseURL: https://api.opendental.com/api/v1
  baseurl_source: declared
  description: CONFIRMED. Patient payments, refunds, and split reallocation.
  name: Open Dental Payments API
  slug: opendental-payments-api
- baseURL: https://api.opendental.com/api/v1
  baseurl_source: declared
  description: CONFIRMED. ProcedureLogs, insurance history, and group notes.
  name: Open Dental Procedures API
  slug: opendental-procedures-api
- baseURL: https://api.opendental.com/api/v1
  baseurl_source: declared
  description: CONFIRMED. Dentists, hygienists, and billing entities.
  name: Open Dental Providers API
  slug: opendental-providers-api
- baseURL: https://api.opendental.com/api/v1
  baseurl_source: declared
  description: MODELED. Hygiene / continuing-care recalls.
  name: Open Dental Recalls API
  slug: opendental-recalls-api
- baseURL: https://api.opendental.com/api/v1
  baseurl_source: declared
  description: MODELED. Referral sources and attachments.
  name: Open Dental Referrals API
  slug: opendental-referrals-api
- baseURL: https://api.opendental.com/api/v1
  baseurl_source: declared
  description: MODELED. Configurable clinical and administrative forms.
  name: Open Dental Sheets API
  slug: opendental-sheets-api
artifact_total: 39
collections:
- collection_type: open
  name: Open Dental Accounts & Ledger API
  slug: open-opendental-accounts-ledger-api
- collection_type: open
  name: Open Dental Accounts & Ledger Appointments API
  slug: open-opendental-appointments-api
- collection_type: open
  name: Open Dental Accounts & Ledger Claims API
  slug: open-opendental-claims-api
- collection_type: open
  name: Open Dental Accounts & Ledger Documents API
  slug: open-opendental-documents-api
- collection_type: open
  name: Open Dental Accounts & Ledger Fees & Fee Schedules API
  slug: open-opendental-fees-fee-schedules-api
- collection_type: open
  name: Open Dental Accounts & Ledger Medications & Prescriptions API
  slug: open-opendental-medications-prescriptions-api
- collection_type: open
  name: Open Dental Accounts & Ledger Patients API
  slug: open-opendental-patients-api
- collection_type: open
  name: Open Dental Accounts & Ledger Payments API
  slug: open-opendental-payments-api
- collection_type: open
  name: Open Dental Accounts & Ledger Procedures API
  slug: open-opendental-procedures-api
- collection_type: open
  name: Open Dental Accounts & Ledger Providers API
  slug: open-opendental-providers-api
- collection_type: open
  name: Open Dental Accounts & Ledger Recalls API
  slug: open-opendental-recalls-api
- collection_type: open
  name: Open Dental Accounts & Ledger Referrals API
  slug: open-opendental-referrals-api
- collection_type: open
  name: Open Dental Accounts & Ledger Sheets API
  slug: open-opendental-sheets-api
- collection_type: open
  name: Open Dental API
  slug: open-opendental
common:
- group: design
  href: https://artifacts.apis.io/opendental/rules/opendental-rules.yml
  title: ''
  type: Spectral
  url: rules/opendental-rules.yml
- group: design
  href: https://artifacts.apis.io/opendental/vocabulary/opendental-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opendental-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/opendental/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opendental/errors/opendental-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opendental-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opendental/conformance/opendental-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opendental-conformance.yml
- group: other
  href: https://artifacts.apis.io/opendental/hosts/opendental-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opendental-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.opendental.com/manual/signupportalhelp.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opendental.com/site/privacypolicy.html
- group: other
  href: https://artifacts.apis.io/opendental/capabilities/opendental-capability-edges.yml
  title: Open Dental Business Capability Map
  type: CapabilityMap
  url: capabilities/opendental-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/opendental/agentic-access/opendental-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opendental-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/opendental/security/opendental-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opendental-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/opendental/authentication/opendental-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opendental-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpenDental
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/open-dental-software
- group: company
  title: ''
  type: Website
  url: https://www.opendental.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.opendental.com/site/apispecification.html
- group: commercial
  href: https://artifacts.apis.io/opendental/plans/opendental-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opendental-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opendental/rate-limits/opendental-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opendental-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opendental/finops/opendental-finops.yml
  title: ''
  type: FinOps
  url: finops/opendental-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://opendental.blog/feed/
coverage:
  checked: '2026-12-10'
  detail: API documentation is provided as HTML pages without a machine‑readable OpenAPI/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://www.opendental.com/site/apispecification.html
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-03'
description: Open Dental is dental practice management software with an openly documented public REST API. The API is hosted at Open Dental headquarters (base https://api.opendental.com/api/v1) and lets approved third-party developers read and write practice data - patients, appointments, providers, procedures, insurance claims, payments, ledger adjustments, fee schedules, recalls, documents, medications and prescriptions, referrals, and clinical sheets - on behalf of Open Dental customers. Requests authenticate with a per-application Developer Key and a per-customer Customer Key sent together in an Authorization ODFHIR {DeveloperKey}/{CustomerKey} header. The public spec documents 130+ resource groups with GET/POST/PUT/DELETE operations. Open Dental also runs a local API Service option that talks to the on-premises Open Dental program without routing through Open Dental's servers, and a separate FHIR interface.
finops:
- has_sources: true
  method: generated
  name: Open Dental Finops
  primary_unit: ''
  service_category: Healthcare and Practice Management
  slug: opendental-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opendental.png
layout: provider
modified: '2026-07-03'
name: Open Dental
nav: Providers
network: true
overview: 'Open Dental publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Accounts & Ledger API, Appointments API, Claims API, and 10 more. Tagged areas include Dental, Practice Management, Healthcare, Electronic Health Records, and Patient Records.


  The Open Dental catalog on APIs.io includes 1 Spectral governance ruleset.


  Open Dental''s developer surface includes signup flow, authentication, documentation, engineering blog, and 16 more developer resources.'
plans:
- name: Open Dental Plans Pricing
  plan_count: 3
  slug: opendental-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 4
  name: Open Dental Rate Limits
  slug: opendental-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Open Dental API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 2
  slug: opendental-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 12.1
      score: 13.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.13
  coverage:
    artifact_dirs: 26
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 53.6
    developer_ergonomics: 32.0
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/opendental/opendental-2026-08-07T190545.png
security:
- kind: authentication
  name: Open Dental Authentication
  slug: opendental-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Open Dental Domain Security
  slug: opendental-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: opendental-appointments-create-and-schedule
  slug: opendental-appointments-create-and-schedule
  url: https://artifacts.apis.io/opendental/skills/opendental-appointments-create-and-schedule.md
- name: opendental-claim-create-and-retrieve
  slug: opendental-claim-create-and-retrieve
  url: https://artifacts.apis.io/opendental/skills/opendental-claim-create-and-retrieve.md
- name: opendental-create-and-retrieve-patient
  slug: opendental-create-and-retrieve-patient
  url: https://artifacts.apis.io/opendental/skills/opendental-create-and-retrieve-patient.md
- name: opendental-create-update-adjustments
  slug: opendental-create-update-adjustments
  url: https://artifacts.apis.io/opendental/skills/opendental-create-update-adjustments.md
- name: opendental-payments-create-and-list
  slug: opendental-payments-create-and-list
  url: https://artifacts.apis.io/opendental/skills/opendental-payments-create-and-list.md
slug: opendental
tags:
- Dental
- Practice Management
- Healthcare
- Electronic Health Records
- Patient Records
- REST
website: https://www.opendental.com
---
