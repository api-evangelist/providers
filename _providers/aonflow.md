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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/aonflow/plans/aonflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aonflow-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aonflow/conformance/aonflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aonflow-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aonflow/well-known/aonflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aonflow-well-known.yml
- group: other
  href: https://artifacts.apis.io/aonflow/hosts/aonflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aonflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/aonflow/vendors/aonflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aonflow-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aonflow.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.aonflow.com/blog/integrating-hr-systems-streamlining-employee-onboarding-and-management
- group: auth
  href: https://artifacts.apis.io/aonflow/security/aonflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aonflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aonflow.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.aonflow.com/auth/signup
- group: docs
  title: ''
  type: Documentation
  url: https://aonflow.com/documentation
- group: company
  title: ''
  type: Blog
  url: https://aonflow.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aonflow.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aonflow.com/terms-of-service
- group: operate
  title: ''
  type: Contact
  url: https://aonflow.com/contact
- group: commercial
  href: https://artifacts.apis.io/aonflow/terms/aonflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aonflow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aonflow/privacy/aonflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aonflow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aonflow/eligibility/aonflow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aonflow-eligibility.yml
coverage:
  checked: '2026-10-19'
  detail: Documentation page exists but no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract was found.
  evidence:
  - status: 200
    url: https://aonflow.com/documentation
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-19'
description: Aonflow provides a premier low-code/no-code iPaaS platform enabling businesses to integrate applications and automate processes without code. Founded in California, the company offers secure, scalable integration solutions with a focus on ease of use, real-time data flow, and extensive connector library. Their platform supports rapid deployment, enterprise-grade security, and compliance, serving various industries through a cloud-based service.
image: https://www.aonflow.com/images/og/aonflow-ipaas-solutions.png
layout: provider
modified: '2026-10-19'
name: DAX Software Solutions
nav: Providers
network: true
overview: 'DAX Software Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Integration, iPaaS, Low-Code, and Automation.


  DAX Software Solutions'' developer surface includes pricing, getting-started guide, documentation, engineering blog, and 14 more developer resources.'
plans:
- name: DAX Software Solutions Plans Pricing
  plan_count: 3
  slug: aonflow-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 24.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.54
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 24.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aonflow/aonflow-2026-11-03T120913.png
security:
- kind: domain-security
  name: DAX Software Solutions Domain Security
  slug: aonflow-domain-security
  summary_line: TLSv1.3
slug: aonflow
tags:
- Company
- Integration
- iPaaS
- Low-Code
- Automation
website: https://aonflow.com/
---
