---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/exo/security/exo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.exo.inc/
- group: docs
  title: ''
  type: Documentation
  url: https://support.exo.inc/hc/en-us
- group: start
  title: ''
  type: GettingStarted
  url: https://support.exo.inc/hc/en-us/sections/22799151240603-Sign-In
- group: operate
  title: ''
  type: Support
  url: https://www.exo.inc/contact
- group: company
  title: ''
  type: Blog
  url: https://www.exo.inc/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/exo-imaging
- group: commercial
  title: ''
  type: Pricing
  url: https://store.exo.inc/
- group: start
  title: ''
  type: Login
  url: https://cloud.exoworks.inc/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://store.exo.inc/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.exo.inc/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.exo.inc/security-trust-center
- group: auth
  title: ''
  type: Compliance
  url: https://www.exo.inc/security-trust-center/security
- group: other
  title: ''
  type: Investments
  url: https://www.exo.inc/investors
- group: company
  title: ''
  type: Careers
  url: https://www.exo.inc/careers
- group: auth
  href: https://artifacts.apis.io/exo/authentication/exo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exo-authentication.yml
- group: design
  href: https://artifacts.apis.io/exo/conformance/exo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exo-conformance.yml
- group: design
  href: https://artifacts.apis.io/exo/lifecycle/exo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/exo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/exo/changelog/exo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/exo-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/exo/plans/exo-plans.yml
  title: ''
  type: Plans
  url: plans/exo-plans.yml
- group: agent
  href: https://artifacts.apis.io/exo/llms/exo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exo-llms.txt
- group: other
  href: https://artifacts.apis.io/exo/events/exo-iris-activity-events.yml
  title: ''
  type: EventCatalog
  url: events/exo-iris-activity-events.yml
- group: auth
  href: https://artifacts.apis.io/exo/security/exo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/exo-trust-center.yml
- group: other
  href: https://artifacts.apis.io/exo/privacy/exo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/exo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/exo/compliance/exo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/exo-compliance.yml
created: '2026-08-04'
description: Exo (Exo Imaging, Inc.) is a Santa Clara, California medical imaging company building a handheld ultrasound ecosystem for point-of-care ultrasound (POCUS). Its silicon-based Exo Iris handheld probe pairs an FDA-cleared, on-device AI suite (SweepAI, cardiac and lung assessment, hemodynamics indicators) with Exo Works, an AWS-hosted POCUS workflow, documentation, billing, QA and credentialing platform. Exo Works is device-agnostic and connects to hospital systems over DICOM (modality worklist, PACS/VNA) and HL7 (ADT, ultrasound orders, exam results), with SAML single sign-on and Active Directory. Exo publishes no public developer API, OpenAPI, SDK or developer portal; its integration surface is the DICOM/HL7 interface engine documented for hospital IT, and its production API host (api.prod.exoworks.inc) is private to the Exo Works clients.
image: https://images.ctfassets.net/f1onadsih6xk/2h0Ji7EHg7lS6RQLWyECpx/ddb89eb356079629033488b6424535ed/home-resized.png
layout: provider
modified: '2026-08-04'
name: Exo
nav: Providers
network: true
overview: 'Exo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Medical Imaging, and Ultrasound.


  Exo''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, authentication, changelog, and 18 more developer resources.'
plans:
- name: Exo Plans
  plan_count: 11
  slug: exo-plans
random_paper: 12
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 12.1
      score: 25.1
      weight: 0.15
    base: 33.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.92
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 35.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/exo/exo-2026-08-07T165307.png
security:
- kind: authentication
  name: Exo Authentication
  slug: exo-authentication
  summary_line: saml/ldap/password/mfa/biometric · 5 schemes
- kind: domain-security
  name: Exo Domain Security
  slug: exo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Exo Trust Center
  slug: exo-trust-center
  summary_line: HITRUST, SOC 2 Type II, ISO 27001, ISO 27701, HIPAA, GDPR
slug: exo
tags:
- Company
- Health
- Healthcare
- Medical Imaging
- Ultrasound
- Point of Care
- Artificial Intelligence
- Medical Devices
- DICOM
- HL7
website: https://www.exo.inc/
---
