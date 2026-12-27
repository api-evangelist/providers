---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Doctofam Agentic Access
  operation_count: 21
  slug: doctofam-com-agentic-access
  summary_line: 21 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.doctofam.com
  baseurl_source: declared
  description: The Appointments API from Doctofam — 2 operation(s) for appointments.
  name: Doctofam Appointments API
  slug: doctofam-com-appointments-api
- baseURL: https://api.doctofam.com
  baseurl_source: declared
  description: The Clinics API from Doctofam — 2 operation(s) for clinics.
  name: Doctofam Clinics API
  slug: doctofam-com-clinics-api
- baseURL: https://api.doctofam.com
  baseurl_source: declared
  description: The Invoices API from Doctofam — 2 operation(s) for invoices.
  name: Doctofam Invoices API
  slug: doctofam-com-invoices-api
- baseURL: https://api.doctofam.com
  baseurl_source: declared
  description: The Patients API from Doctofam — 2 operation(s) for patients.
  name: Doctofam Patients API
  slug: doctofam-com-patients-api
- baseURL: https://api.doctofam.com
  baseurl_source: declared
  description: The Payments API from Doctofam — 2 operation(s) for payments.
  name: Doctofam Payments API
  slug: doctofam-com-payments-api
- baseURL: https://api.doctofam.com
  baseurl_source: declared
  description: The Procedures API from Doctofam — 2 operation(s) for procedures.
  name: Doctofam Procedures API
  slug: doctofam-com-procedures-api
- baseURL: https://api.doctofam.com
  baseurl_source: declared
  description: The Webhook subscriptions API from Doctofam — 2 operation(s) for webhook subscriptions.
  name: Doctofam Webhook subscriptions API
  slug: doctofam-com-webhook-subscriptions-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/doctofam-com/capabilities/doctofam-com-capability-edges.yml
  title: Doctofam Business Capability Map
  type: CapabilityMap
  url: capabilities/doctofam-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/doctofam-com/agentic-access/doctofam-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/doctofam-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/doctofam-com/rules/doctofam-com-rules.yml
  title: ''
  type: Spectral
  url: rules/doctofam-com-rules.yml
- group: design
  href: https://artifacts.apis.io/doctofam-com/vocabulary/doctofam-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/doctofam-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/doctofam-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/doctofam-com/cli/doctofam-com-cli.yml
  title: ''
  type: CLI
  url: cli/doctofam-com-cli.yml
- group: design
  href: https://artifacts.apis.io/doctofam-com/errors/doctofam-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/doctofam-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/doctofam-com/conformance/doctofam-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doctofam-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/doctofam-com/llms/doctofam-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doctofam-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/doctofam-com/well-known/doctofam-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doctofam-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/doctofam-com/hosts/doctofam-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doctofam-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/doctofam-com/vendors/doctofam-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doctofam-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.doctofam.com/en/terms-and-conditions/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.doctofam.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.doctofam.com/en/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.doctofam.com/en/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://www.doctofam.com/docs/en/
- group: operate
  title: ''
  type: ChangeLog
  url: https://downloads.doctofam.com/releases/windows/1.0.2.0/README.txt
- group: company
  title: ''
  type: Blog
  url: https://www.doctofam.com/blog/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.doctofam.com</span
- group: docs
  title: ''
  type: APIReference
  url: https://www.doctofam.com/api/
- group: auth
  href: https://artifacts.apis.io/doctofam-com/authentication/doctofam-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doctofam-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/doctofam-com/security/doctofam-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doctofam-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doctofam.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://doctofam.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://doctofam.com/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.doctofam.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.doctofam.com/.well-known/skills/index.json
created: '2026-11-05'
description: Doctofam provides modern medical practice management software that streamlines appointments, patient records, and procedures. It offers digital patient records, smart appointment scheduling with SMS and email reminders, treatment and procedure planning tools, and integrated billing and insurance processing for medical practices of all sizes.
image: https://www.imagelato.com/images/og-doctofam-en-cfcf1743.jpg
layout: provider
modified: '2026-11-05'
name: Doctofam
nav: Providers
network: true
overview: 'Doctofam publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Appointments API, Clinics API, Invoices API, and 4 more. Tagged areas include Medical Practice Management, Appointment Scheduling, and Billing and Insurance.


  The Doctofam catalog on APIs.io includes 1 Spectral governance ruleset.


  Doctofam''s developer surface includes CLI, pricing, documentation, changelog, engineering blog, API reference, authentication, and 21 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Doctofam API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 3
  slug: doctofam-com-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 16.6
      score: 18.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.01
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 53.0
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Doctofam Authentication
  slug: doctofam-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Doctofam Domain Security
  slug: doctofam-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: doctofam-com-appointments-create-and-retrieve
  slug: doctofam-com-appointments-create-and-retrieve
  url: https://artifacts.apis.io/doctofam-com/skills/doctofam-com-appointments-create-and-retrieve.md
- name: doctofam-com-create-and-retrieve-invoice
  slug: doctofam-com-create-and-retrieve-invoice
  url: https://artifacts.apis.io/doctofam-com/skills/doctofam-com-create-and-retrieve-invoice.md
- name: doctofam-com-create-and-retrieve-patient
  slug: doctofam-com-create-and-retrieve-patient
  url: https://artifacts.apis.io/doctofam-com/skills/doctofam-com-create-and-retrieve-patient.md
- name: doctofam-com-payments-create-and-retrieve
  slug: doctofam-com-payments-create-and-retrieve
  url: https://artifacts.apis.io/doctofam-com/skills/doctofam-com-payments-create-and-retrieve.md
- name: doctofam-com-webhook-subscriptions-create
  slug: doctofam-com-webhook-subscriptions-create
  url: https://artifacts.apis.io/doctofam-com/skills/doctofam-com-webhook-subscriptions-create.md
slug: doctofam-com
tags:
- Medical Practice Management
- Appointment Scheduling
- Billing and Insurance
website: https://doctofam.com/
---
