---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/formdr/plans/formdr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formdr-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.formdr.com/
- group: design
  href: https://artifacts.apis.io/formdr/conformance/formdr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formdr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/formdr/well-known/formdr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formdr-well-known.yml
- group: other
  href: https://artifacts.apis.io/formdr/hosts/formdr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formdr-hosts.yml
- group: other
  href: https://artifacts.apis.io/formdr/vendors/formdr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formdr-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://formdr.com/register/
- group: other
  title: ''
  type: Leadership
  url: https://formdr.com/team/
- group: auth
  href: https://artifacts.apis.io/formdr/security/formdr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/formdr-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/formdr/security/formdr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formdr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formdr.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://formdr.com/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://guide.formdr.com/
- group: docs
  title: ''
  type: APIReference
  url: https://formdr.com/developer/
- group: start
  title: ''
  type: GettingStarted
  url: https://formdr.com/get-a-demo/
- group: operate
  title: ''
  type: Support
  url: https://guide.formdr.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://formdr.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://formdr.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://formdr.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://formdr.com/privacy-policy/
coverage:
  checked: '2026-11-15'
  detail: Developer documentation page loads via JavaScript and provides no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://formdr.com/developer/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: FormDoctor provides HIPAA‑compliant online patient intake software that lets healthcare practices send, collect, and store electronic forms, signatures, and supporting documents. The platform includes features such as form building, document signing, scheduling, messaging, and integration with electronic health record systems for single, multi‑practice, and enterprise providers.
layout: provider
modified: '2026-11-15'
name: FormDr
nav: Providers
network: true
overview: 'FormDr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, HIPAA, Forms, Patient Intake, and Software-as-a-Service.


  FormDr''s developer surface includes signup flow, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: FormDr Plans Pricing
  plan_count: 4
  slug: formdr-plans-pricing
random_paper: 10
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 12.1
      score: 19.7
      weight: 0.15
    base: 30.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.7
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 31.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/formdr/formdr-2026-12-08T210501.png
security:
- kind: domain-security
  name: FormDr Domain Security
  slug: formdr-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: FormDr Trust Center
  slug: formdr-trust-center
  summary_line: HIPAA
slug: formdr
tags:
- Healthcare
- HIPAA
- Forms
- Patient Intake
- Software-as-a-Service
website: https://formdr.com/
---
