---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
    rate_limit_signal: documented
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
- group: commercial
  title: ''
  type: Pricing
  url: https://synapsehealth.com/plans
- group: auth
  href: https://artifacts.apis.io/synapse-health/security/synapse-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/synapse-health-trust-center.yml
- group: design
  href: https://artifacts.apis.io/synapse-health/lifecycle/synapse-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/synapse-health-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/synapse-health/hosts/synapse-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/synapse-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/synapse-health/vendors/synapse-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/synapse-health-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.synapsehealth.com/
- group: auth
  href: https://artifacts.apis.io/synapse-health/security/synapse-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synapse-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://synapsehealth.com/
- group: company
  title: ''
  type: Blog
  url: https://synapsehealth.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://synapsehealth.com/patient-help/getting-started
- group: operate
  title: ''
  type: HelpCenter
  url: https://synapsehealth.com/patient-help/
- group: operate
  title: ''
  type: Support
  url: https://synapsehealth.com/contact
- group: start
  title: ''
  type: Login
  url: https://synapsehealth.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://synapsehealth.com/hipaa-notice-of-privacy-practices/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://synapsehealth.com/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/synapsehealthdme/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://synapsehealth.com/hipaa-notice-of-privacy-practices/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://synapsehealth.com/hipaa-notice-of-privacy-practices/
coverage:
  checked: '2026-12-24'
  detail: synapsehealth.com is a WordPress marketing site for a DME ordering service whose portals (Connect, Fulfill, Deliver, Equip, MyDME) are login-only, and EHR integration is offered only by emailing hospitalsuccess@ or outpatientsuccess@synapsehealth.com with no public API, docs or spec on any of its hosts.
  evidence:
  - status: 200
    url: https://synapsehealth.com/prescribers
  - status: 404
    url: https://synapsehealth.com/developers
  - status: 404
    url: https://synapsehealth.com/api
  - status: 404
    url: https://synapsehealth.com/llms.txt
  - status: 200
    url: https://mydme.synapsehealth.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Synapse Health provides a connected platform for ordering, delivering, and managing durable medical equipment and supplies. It offers portals for patients, prescribers, DME providers, and health plans to streamline documentation, ordering, fulfillment, and payment processes.
layout: provider
modified: '2026-12-24'
name: Synapse Health
nav: Providers
network: true
overview: 'Synapse Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include DME, Patient Portal, Prescriber Tools, Health Plans, and Medical Supplies.


  Synapse Health''s developer surface includes pricing, engineering blog, getting-started guide, support, and 14 more developer resources.'
plans:
- name: Synapse Health Plans Pricing
  plan_count: 0
  slug: synapse-health-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Synapse Health Rate Limits
  slug: synapse-health-rate-limits
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 12.1
      score: 18.4
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.5
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 44.6
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Synapse Health Domain Security
  slug: synapse-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Synapse Health Trust Center
  slug: synapse-health-trust-center
  summary_line: trust center published
slug: synapse-health
tags:
- DME
- Patient Portal
- Prescriber Tools
- Health Plans
- Medical Supplies
- In Home
- Equip
website: https://synapsehealth.com/
---
