---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
- group: auth
  href: https://artifacts.apis.io/salt-labs/security/salt-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salt-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.saltlabs.com/
- group: company
  title: ''
  type: Blog
  url: https://www.saltlabs.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.saltlabs.com/contact-salt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.saltlabs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.saltlabs.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.saltlabs.com/
- group: design
  href: https://artifacts.apis.io/salt-labs/lifecycle/salt-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/salt-labs-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/salt-labs/llms/salt-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salt-labs-llms.txt
- group: commercial
  href: https://artifacts.apis.io/salt-labs/plans/salt-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salt-labs-plans-pricing.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/salt-labs_stock/
- group: commercial
  href: https://artifacts.apis.io/salt-labs/terms/salt-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/salt-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/salt-labs/privacy/salt-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/salt-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/salt-labs/eligibility/salt-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/salt-labs-eligibility.yml
coverage:
  checked: '2026-08-26'
  detail: Salt Labs ships an employee-facing mobile rewards app and an employer program sold through a demo form; its full 30-URL sitemap has no developer, docs or API section, no api./developer./ docs. subdomain resolves, and every contract-discovery path on www.saltlabs.com and app.saltlabs.com returns a discriminating 404 — the only machine-readable thing it publishes is the Atlassian Statuspage JSON feed at status.saltlabs.com.
  evidence:
  - status: 200
    url: https://www.saltlabs.com/sitemap.xml
  - status: 404
    url: https://www.saltlabs.com/openapi.json
  - status: 404
    url: https://app.saltlabs.com/api/v1/openapi.json
  - status: 404
    url: https://www.saltlabs.com/.well-known/agent-card.json
  - status: 200
    url: https://status.saltlabs.com/api/v2/summary.json
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Salt Labs is the New York company behind Salt, an employee rewards and loyalty benefit for hourly and frontline workers. Founded in 2022 by Jason Lee and founding members of DailyPay, Salt turns time worked into a points-based asset: an employee earns one Salt for every hour on the job through the Salt Rewards mobile app, and redeems accumulated Salt for merchandise, travel, experiences, education benefits, and investment products such as stock and treasury bonds. Salt is sold to employers across transportation, contact centers, hospitality, and parking services as a retention and engagement program modeled on airline miles and credit-card points. Salt Labs was acquired by Chime Financial in June 2024 and now operates as "Salt, a Chime Company", with founder Jason Lee leading the Chime Enterprise business unit. Salt Labs publishes no public developer program, API reference, or machine-readable contract; its only machine-readable first-party surface is the Atlassian Statuspage
  at status.saltlabs.com, which exposes public JSON and RSS availability feeds for the Salt App Backend.'
image: https://cdn.prod.website-files.com/673d09a76252e35aac1b746f/67a3ee4ca2a4290b140b26d8_Salt-opengraph.jpg
layout: provider
modified: '2026-08-26'
name: Salt Labs
nav: Providers
network: true
overview: 'Salt Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employee Rewards, Loyalty, Human Resources, and Employee Benefits.


  Salt Labs'' developer surface includes engineering blog, support, and 12 more developer resources.'
plans:
- name: Salt Labs Plans Pricing
  plan_count: 0
  slug: salt-labs-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.22
      facet: regulatory
      mean: 18.8
      score: 10.7
      weight: 0.15
    base: 15.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.36
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/salt-labs/salt-labs-2026-09-02T154329.png
security:
- kind: domain-security
  name: Salt Labs Domain Security
  slug: salt-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: salt-labs
tags:
- Company
- Employee Rewards
- Loyalty
- Human Resources
- Employee Benefits
- Frontline Workers
- Financial Wellness
- Fintech
- Employee Engagement
- Employee Retention
- Loyalty & Incentives
website: https://www.saltlabs.com/
---
