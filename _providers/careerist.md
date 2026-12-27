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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/careerist/hosts/careerist-hosts.yml
  title: ''
  type: Hosts
  url: hosts/careerist-hosts.yml
- group: other
  href: https://artifacts.apis.io/careerist/vendors/careerist-vendors.yml
  title: ''
  type: Vendors
  url: vendors/careerist-vendors.yml
- group: auth
  href: https://artifacts.apis.io/careerist/security/careerist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/careerist-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://careerist.cc/
- group: docs
  title: ''
  type: Documentation
  url: https://careerist.cc/about
- group: start
  title: ''
  type: GettingStarted
  url: https://careerist.cc/ai-automation
- group: commercial
  title: ''
  type: Pricing
  url: https://careerist.cc/payments
- group: commercial
  title: ''
  type: TermsOfService
  url: https://careerist.cc/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://careerist.cc/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://careerist.cc/insights
- group: commercial
  href: https://artifacts.apis.io/careerist/terms/careerist-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/careerist-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/careerist/privacy/careerist-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/careerist-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/careerist/eligibility/careerist-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/careerist-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/careerist/data-license/careerist-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/careerist-data-license.yml
coverage:
  checked: 2026-10-07 'Careerist is an online education platform that helps individuals launch tech careers quickly. It offers programs in AI automation, QA engineering, and software development, providing mentorship, internships, and a money‑back guarantee. The service includes free tools like CV builders and salary calculators, flexible payment options, and a community of partners and ambassadors.'
  detail: The developer docs pages return JavaScript-rendered shells with no machine‑readable OpenAPI spec.
  evidence:
  - status: 404
    url: https://careerist.cc/docs
  - status: 301
    url: https://api.careerist.cc/docs/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-07'
description: Careerist is an online education platform that helps individuals launch tech careers quickly. It offers programs in AI automation, QA engineering, and software development, providing mentorship, internships, and a money‑back guarantee.
image: https://careerist.cc/cdn/uploads/landings/og/1645001476613/og-1645001476462.jpeg
layout: provider
modified: '2026-10-07'
name: Careerist
nav: Providers
network: true
overview: 'Careerist is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tech Education, Career Training, AI Automation, Internship, and Career Coaching.


  Careerist''s developer surface includes documentation, getting-started guide, pricing, engineering blog, and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 17.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.66
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/careerist/careerist-2026-11-03T123325.png
security:
- kind: domain-security
  name: Careerist Domain Security
  slug: careerist-domain-security
  summary_line: TLSv1.3
slug: careerist
tags:
- Tech Education
- Career Training
- AI Automation
- Internship
- Career Coaching
website: https://careerist.cc/
---
