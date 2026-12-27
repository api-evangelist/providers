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
  - rate-limits
  - security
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 1
  name: Yezza Agentic Access
  operation_count: 48
  slug: yezza-agentic-access
  summary_line: 48 operations · 25 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://developer.yezza.com
  baseurl_source: declared
  description: Slot search, booking, reschedule, cancel, emails.
  name: Yezza Appointments API
  slug: yezza-appointments-api
- baseURL: https://developer.yezza.com
  baseurl_source: declared
  description: Define per-clinic custom patient fields.
  name: Yezza Custom fields API
  slug: yezza-custom-fields-api
- baseURL: https://developer.yezza.com
  baseurl_source: declared
  description: A patient's ongoing medications.
  name: Yezza Medications API
  slug: yezza-medications-api
- baseURL: https://developer.yezza.com
  baseurl_source: declared
  description: Records, medical record, visit history, custom data, documents.
  name: Yezza Patients API
  slug: yezza-patients-api
- baseURL: https://developer.yezza.com
  baseurl_source: declared
  description: Check-in queue and visit completion.
  name: Yezza Registrations API
  slug: yezza-registrations-api
- baseURL: https://developer.yezza.com
  baseurl_source: declared
  description: Family/guardian links between patients.
  name: Yezza Relationships API
  slug: yezza-relationships-api
- baseURL: https://developer.yezza.com
  baseurl_source: declared
  description: What your clinic offers and patients can book.
  name: Yezza Services API
  slug: yezza-services-api
- baseURL: https://developer.yezza.com
  baseurl_source: declared
  description: Readings recorded against a consultation.
  name: Yezza Vital signs API
  slug: yezza-vital-signs-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/yezza/agentic-access/yezza-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yezza-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/yezza/rate-limits/yezza-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yezza-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/yezza/plans/yezza-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yezza-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/yezza/rules/yezza-rules.yml
  title: ''
  type: Spectral
  url: rules/yezza-rules.yml
- group: design
  href: https://artifacts.apis.io/yezza/vocabulary/yezza-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yezza-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/yezza/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/yezza/changelog/yezza-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/yezza-changelog.yml
- group: design
  href: https://artifacts.apis.io/yezza/conventions/yezza-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yezza-conventions.yml
- group: auth
  href: https://artifacts.apis.io/yezza/scopes/yezza-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/yezza-scopes.yml
- group: operate
  href: https://artifacts.apis.io/yezza/lifecycle/yezza-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/yezza-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.yezza.com/
- group: design
  href: https://artifacts.apis.io/yezza/lifecycle/yezza-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/yezza-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/yezza/errors/yezza-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yezza-problem-types.yml
- group: design
  href: https://artifacts.apis.io/yezza/conformance/yezza-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yezza-conformance.yml
- group: other
  href: https://artifacts.apis.io/yezza/overlays/yezza-clinic-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/yezza-clinic-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/yezza/llms/yezza-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yezza-llms.txt
- group: other
  href: https://artifacts.apis.io/yezza/hosts/yezza-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/yezza-hosts.yml
- group: build
  href: https://artifacts.apis.io/yezza/integrations/yezza-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/yezza-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/yezza/vendors/yezza-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/yezza-vendors.yml
- group: auth
  href: https://artifacts.apis.io/yezza/authentication/yezza-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yezza-authentication.yml
- group: auth
  href: https://artifacts.apis.io/yezza/security/yezza-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yezza-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yezza.com
- group: company
  title: ''
  type: Blog
  url: https://blog.yezza.com/
- group: docs
  title: ''
  type: Documentation
  url: https://yezza.com/resources/
- group: start
  title: ''
  type: GettingStarted
  url: https://yezza.com/resources/help/getting-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://yezza.com/whats-new/
- group: commercial
  title: ''
  type: Pricing
  url: https://yezza.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://dashboard.yezza.com
- group: operate
  title: ''
  type: Support
  url: https://help.yezza.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yezza.com/terms-condition/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yezza.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/yezza
created: '2026-12-24'
description: Yezza (Yezza Tech Sdn Bhd) is a Malaysian Y Combinator-backed company that builds Clinic OS, a cloud clinic management system designed and built in Malaysia for Malaysian clinics. It covers patient registration, queue management, electronic medical records (EMR), billing, panel claims, LHDN e-invoicing, inventory, appointments, reviews and patient rewards, with editions for GP, dental, aesthetic, physiotherapy, multi-branch and other specialist clinics.
image: https://yezza.com/wp-content/themes/yezza/assets/img/yezza-logo-words-and-icon-01.svg
layout: provider
modified: '2026-12-24'
name: Yezza
nav: Providers
network: true
overview: 'Yezza publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Appointments API, Custom fields API, Medications API, and 5 more. Tagged areas include Company, Healthcare, Clinic Management, Electronic Health Records, and Practice Management.


  The Yezza catalog on APIs.io includes 1 Spectral governance ruleset.


  Yezza''s developer surface includes changelog, authentication, engineering blog, documentation, getting-started guide, pricing, support, and 25 more developer resources.'
plans:
- name: Yezza Plans Pricing
  plan_count: 2
  slug: yezza-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: Yezza Rate Limits
  slug: yezza-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Yezza API Rules
  rule_count: 49
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 3
  slug: yezza-rules
scopes:
- name: Yezza Scopes
  scope_count: 15
  slug: yezza-scopes
  summary_line: 15 scopes
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 12.1
      score: 21.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 51.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.3
  coverage:
    artifact_dirs: 26
    catalog_earned: 58.8
    catalog_earned_first_party: 16.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 61.5
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Yezza Authentication
  slug: yezza-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Yezza Domain Security
  slug: yezza-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: book-appointment
  slug: yezza-book-appointment
  url: https://artifacts.apis.io/yezza/skills/yezza-book-appointment.md
- name: patient-check-in
  slug: yezza-patient-check-in
  url: https://artifacts.apis.io/yezza/skills/yezza-patient-check-in.md
- name: patient-clinical-record
  slug: yezza-patient-clinical-record
  url: https://artifacts.apis.io/yezza/skills/yezza-patient-clinical-record.md
slug: yezza
tags:
- Company
- Healthcare
- Clinic Management
- Electronic Health Records
- Practice Management
- Software-as-a-Service
- Malaysia
- E-Invoicing
website: https://yezza.com
---
