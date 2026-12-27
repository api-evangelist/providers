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
  href: https://artifacts.apis.io/cactus/plans/cactus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cactus-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cactus/conformance/cactus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cactus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cactus/llms/cactus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cactus-llms.txt
- group: other
  href: https://artifacts.apis.io/cactus/hosts/cactus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cactus-hosts.yml
- group: other
  href: https://artifacts.apis.io/cactus/vendors/cactus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cactus-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oncactus.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oncactus.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://oncactus.com/how-it-works/call-forwarding-setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oncactus
- group: auth
  href: https://artifacts.apis.io/cactus/security/cactus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cactus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oncactus.com
- group: company
  title: ''
  type: Blog
  url: https://oncactus.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://oncactus.com/pricing
- group: company
  title: ''
  type: About
  url: https://oncactus.com/about
coverage:
  checked: '2026-12-13'
  detail: No OpenAPI or other machine‑readable contract is published; attempts to fetch common spec URLs returned 404.
  evidence:
  - status: 404
    url: https://oncactus.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Cactus is the operations partner for home service businesses, helping independent contractors manage jobs, staff, and finances. Founded by Y Combinator alumni Ajith Govind and Avinash Joshi, the platform offers marketing, scheduling, invoicing, and payment tools, charging only when customers succeed. It serves HVAC, plumbing, roofing, electrical, and restoration services across 20+ states, providing a SaaS solution that streamlines office tasks and boosts profitability for small businesses.
image: https://oncactus.com/share/home.jpg
layout: provider
modified: '2026-12-13'
name: Cactus
nav: Providers
network: true
overview: 'Cactus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Services, Software-as-a-Service, and Partners.


  Cactus'' developer surface includes getting-started guide, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Cactus Plans Pricing
  plan_count: 2
  slug: cactus-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 18.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 46.4
    operational_transparency: 4.8
  previous_composite: 18.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cactus Domain Security
  slug: cactus-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cactus
tags:
- Company
- Home Services
- Software-as-a-Service
- Partners
website: https://oncactus.com
---
