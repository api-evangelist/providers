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
api_count: 1
apis:
- description: Kay provides an AI‑powered workforce for insurance operations. The public website documents a demo and pricing but no machine‑readable API contract was found.
  name: Kay API
  slug: kay-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/kay/hosts/kay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kay-hosts.yml
- group: other
  href: https://artifacts.apis.io/kay/vendors/kay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kay-vendors.yml
- group: build
  href: https://artifacts.apis.io/kay/packages/kay-packages.yml
  title: ''
  type: SDKs
  url: packages/kay-packages.yml
- group: build
  href: https://artifacts.apis.io/kay/packages/kay-packages.yml
  title: ''
  type: Packages
  url: packages/kay-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kay.ai/terms-of-use-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kay.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://kay.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://kay.ai/blog
- group: auth
  href: https://artifacts.apis.io/kay/security/kay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kay.ai/
coverage:
  checked: '2026-12-18'
  detail: Demo page loads content via JavaScript; no machine‑readable API spec is available.
  evidence:
  - status: 200
    url: https://kay.ai/demo
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Kay provides an AI-powered workforce for insurance operations, automating busywork such as submissions, renewals, and servicing. By integrating with agency and brokerage workflows, Kay’s platform eliminates repetitive tasks, improves efficiency, and reduces processing time for insurers. The solution is tailored for insurance agencies, brokers, and carriers seeking to streamline operations with intelligent automation.
image: https://cdn.prod.website-files.com/67b6f071068c3337286c7dd5/67c70e573c2a505736bffabc_main.jpg
layout: provider
modified: '2026-12-17'
name: Kay
nav: Providers
network: true
overview: 'Kay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Insurance, Automation, and Workforce.


  Kay''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Kay Plans Pricing
  plan_count: 0
  slug: kay-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 16.6
      score: 10.0
      weight: 0.15
    base: 12.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kay Domain Security
  slug: kay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kay
tags:
- Company
- Artificial Intelligence
- Insurance
- Automation
- Workforce
website: https://kay.ai/
---
