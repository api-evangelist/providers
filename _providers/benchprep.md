---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for BenchPrep platform, described in the Getting Started page.
  name: BenchPrep API
  slug: benchprep-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.benchprep.com/rss.xml
- group: commercial
  href: https://artifacts.apis.io/benchprep/plans/benchprep-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/benchprep-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/benchprep/conformance/benchprep-conformance.yml
  title: ''
  type: Conformance
  url: conformance/benchprep-conformance.yml
- group: auth
  href: https://artifacts.apis.io/benchprep/well-known/benchprep-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/benchprep-status-security.txt
- group: agent
  href: https://artifacts.apis.io/benchprep/well-known/benchprep-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/benchprep-well-known.yml
- group: other
  href: https://artifacts.apis.io/benchprep/hosts/benchprep-hosts.yml
  title: ''
  type: Hosts
  url: hosts/benchprep-hosts.yml
- group: other
  href: https://artifacts.apis.io/benchprep/vendors/benchprep-vendors.yml
  title: ''
  type: Vendors
  url: vendors/benchprep-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.benchprep.com/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.benchprep.com/
- group: auth
  title: ''
  type: Security
  url: https://www.benchprep.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.benchprep.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://benchprep.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://blog.benchprep.com/getting-started-with-benchpreps-zoom-meetings-integration
- group: auth
  href: https://artifacts.apis.io/benchprep/security/benchprep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/benchprep-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.benchprep.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.benchprep.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.benchprep.com/pricing
- group: operate
  title: ''
  type: Contact
  url: https://www.benchprep.com/contact-us
- group: operate
  title: ''
  type: Support
  url: https://support.benchprep.com/home/
- group: commercial
  href: https://artifacts.apis.io/benchprep/terms/benchprep-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/benchprep-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/benchprep/privacy/benchprep-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/benchprep-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/benchprep/eligibility/benchprep-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/benchprep-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/benchprep/ai-preferences/benchprep-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/benchprep-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/benchprep/data-license/benchprep-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/benchprep-data-license.yml
coverage:
  checked: '2026-09-27'
  detail: Getting Started page renders HTML with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.benchprep.com/get-started
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-27'
description: BenchPrep provides a cloud‑based learning management system that helps organizations deliver certification training, exam preparation, and continuing education. Their platform includes AI‑driven learning technology, reporting tools, content management, and integrations, serving enterprises, associations, and educational institutions worldwide.
image: https://cdn.prod.website-files.com/613a53a94111286b54741135/617ae672da9be9e6152bc7f7_opengraph%20image-home2.png
layout: provider
modified: '2026-10-06'
name: BenchPrep
nav: Providers
network: true
overview: 'BenchPrep is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, LMS, Education, Training, and Software-as-a-Service.


  BenchPrep''s developer surface includes getting-started guide, engineering blog, pricing, support, and 20 more developer resources.'
plans:
- name: BenchPrep Plans Pricing
  plan_count: 1
  slug: benchprep-plans-pricing
random_paper: 31
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 18.4
      score: 20.9
      weight: 0.15
    base: 27.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.08
  coverage:
    artifact_dirs: 14
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 67.9
    operational_transparency: 23.8
  previous_composite: 28.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/benchprep/benchprep-2026-10-11T101857.png
security:
- kind: domain-security
  name: BenchPrep Domain Security
  slug: benchprep-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: benchprep
tags:
- Company
- LMS
- Education
- Training
- Software-as-a-Service
website: https://www.benchprep.com/
---
