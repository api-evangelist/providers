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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/hr-cloud/plans/hr-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hr-cloud-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hr-cloud/llms/hr-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hr-cloud-llms.txt
- group: other
  href: https://artifacts.apis.io/hr-cloud/hosts/hr-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hr-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/hr-cloud/vendors/hr-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hr-cloud-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hrcloud.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hrcloud.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hrcloud.com/workmates/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.hrcloud.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HRCloud
- group: auth
  href: https://artifacts.apis.io/hr-cloud/security/hr-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hr-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hrcloud.com/
- group: commercial
  href: https://artifacts.apis.io/hr-cloud/terms/hr-cloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hr-cloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hr-cloud/privacy/hr-cloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hr-cloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hr-cloud/eligibility/hr-cloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hr-cloud-eligibility.yml
coverage:
  checked: '2026-10-27'
  detail: HR Cloud documentation pages return HTML shells requiring JavaScript rendering, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://www.hrcloud.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-26'
description: HR Cloud provides an AI‑powered enterprise HR platform designed for frontline teams. It unifies onboarding, core HR, employee engagement, time‑off, performance management and payroll in a single cloud solution. The platform offers a mobile‑first experience, integrates with popular tools, and includes features such as Maya AI onboarding assistant, employee recognition, shift planning and robust reporting, aimed at improving workforce productivity and compliance.
image: https://www.hrcloud.com/og-image.jpg
layout: provider
modified: '2026-10-26'
name: HR Cloud
nav: Providers
network: true
overview: 'HR Cloud is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Human Resources, Software-as-a-Service, Frontline, and Artificial Intelligence.


  HR Cloud''s developer surface includes pricing, engineering blog, and 12 more developer resources.'
plans:
- name: HR Cloud Plans Pricing
  plan_count: 3
  slug: hr-cloud-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.8
      score: 10.0
      weight: 0.15
    base: 16.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.04
  coverage:
    artifact_dirs: 15
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 4.8
  previous_composite: 15.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hr-cloud/hr-cloud-2026-11-03T133508.png
security:
- kind: domain-security
  name: HR Cloud Domain Security
  slug: hr-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hr-cloud
tags:
- Human Resources
- Software-as-a-Service
- Frontline
- Artificial Intelligence
website: https://www.hrcloud.com/
---
