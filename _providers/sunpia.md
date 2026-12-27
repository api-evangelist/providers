---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/sunpia/hosts/sunpia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sunpia-hosts.yml
- group: other
  href: https://artifacts.apis.io/sunpia/vendors/sunpia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sunpia-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sunpia/security/sunpia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunpia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sunpia.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sunpia.io/privacy-policy/
- group: start
  title: Sunpia waitlist
  type: SignUp
  url: https://forms.gle/NzWVGMkMYcmxir8t9
coverage:
  checked: '2026-12-24'
  detail: sunpia.io is a single pre-launch landing page with a Google Forms waitlist; its /docs and /blog paths serve only the unmodified Docusaurus starter template, and no API host, spec, SDK or llms.txt exists.
  evidence:
  - status: 200
    url: https://sunpia.io/
  - status: 200
    url: https://sunpia.io/docs/intro
  - status: 404
    url: https://sunpia.io/llms.txt
  - status: 404
    url: https://registry.npmjs.org/sunpia
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Sunpia Inc is a Y Combinator-backed startup building developer tooling for serverless infrastructure: developers annotate their existing code and Sunpia automatically designs a microservice version of it that they can deploy on their own cloud, vendor-agnostic across AWS, Azure, GCP and IBM for higher redundancy. The product is pre-launch and offered through a waitlist; no public API, documentation or SDK is published.'
layout: provider
modified: '2026-12-24'
name: Sunpia
nav: Providers
network: true
overview: 'Sunpia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Serverless, Cloud Infrastructure, Microservices, and Developer Tools.


  Sunpia''s developer surface includes signup flow and 5 more developer resources.'
plans:
- name: Sunpia Plans Pricing
  plan_count: 0
  slug: sunpia-plans-pricing
random_paper: 16
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.9
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sunpia Domain Security
  slug: sunpia-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sunpia
tags:
- Company
- Serverless
- Cloud Infrastructure
- Microservices
- Developer Tools
- Multi-Cloud
website: https://sunpia.io/
---
