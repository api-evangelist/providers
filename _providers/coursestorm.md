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
  href: https://artifacts.apis.io/coursestorm/plans/coursestorm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coursestorm-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coursestorm/conformance/coursestorm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coursestorm-conformance.yml
- group: other
  href: https://artifacts.apis.io/coursestorm/hosts/coursestorm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coursestorm-hosts.yml
- group: other
  href: https://artifacts.apis.io/coursestorm/vendors/coursestorm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coursestorm-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coursestorm/security/coursestorm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coursestorm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coursestorm.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.coursestorm.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.coursestorm.com/get-a-free-demo
- group: operate
  title: ''
  type: Support
  url: https://www.coursestorm.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.coursestorm.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coursestorm.com/pricing
coverage:
  checked: '2026-10-27'
  detail: The provider's documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.coursestorm.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: CourseStorm provides cloud‑based class registration and management software for arts, community, and continuing education programs. It streamlines enrollment, payments, scheduling, reporting, and communications, helping organizations save time and grow their education offerings. The platform offers features such as class management, integrated payments, growth analytics, and customizable registration forms, targeting schools, nonprofits, and community groups across the United States.
image: https://cdn.prod.website-files.com/67bf68dcd823c76088e867ed/67d42b45c77645f4d16a3ec6_CourseStorm%20Preview%20Image.png
layout: provider
modified: '2026-10-27'
name: CourseStorm
nav: Providers
network: true
overview: 'CourseStorm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Software-as-a-Service, Registration, Community, and Arts.


  CourseStorm''s developer surface includes getting-started guide, support, engineering blog, pricing, and 7 more developer resources.'
plans:
- name: CourseStorm Plans Pricing
  plan_count: 8
  slug: coursestorm-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.72
      facet: regulatory
      mean: 18.4
      score: 6.9
      weight: 0.15
    base: 19.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.66
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coursestorm/coursestorm-2026-11-03T125440.png
security:
- kind: domain-security
  name: CourseStorm Domain Security
  slug: coursestorm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coursestorm
tags:
- Education
- Software-as-a-Service
- Registration
- Community
- Arts
website: https://www.coursestorm.com/
---
