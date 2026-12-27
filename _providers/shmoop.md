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
- group: other
  href: https://artifacts.apis.io/shmoop/vendors/shmoop-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shmoop-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/shmoop/plans/shmoop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shmoop-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/shmoop/hosts/shmoop-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shmoop-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shmoop.com/public/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.shmoop.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.shmoop.com/register-extended.html?origin_page=%2Fpublic%2Fprivacy%2F
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shmoop.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shmoop.com/subscriptions/plans.html
- group: other
  title: ''
  type: Leadership
  url: https://www.shmoop.com/about/leadership
- group: company
  title: ''
  type: Blog
  url: https://blog.shmoop.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shmoop
- group: auth
  href: https://artifacts.apis.io/shmoop/security/shmoop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shmoop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shmoop.com
coverage:
  checked: '2026-12-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found despite documentation pages.
  evidence:
  - status: 0
    url: https://api.shmoop.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Shmoop is an education technology solutions company that provides engaging digital classroom tools and solutions aimed at easing the stress of the learning environment. Shmoop’s four core products support grades 6-12 and include The Shmoop Heartbeat™, Courses & Content, Test Readiness, and Intervention. More than 6M monthly users and thousands of schools and districts across the world use Shmoop to support curriculum, social‑emotional learning, intervention and test readiness programs.
layout: provider
modified: '2026-12-21'
name: Shmoop
nav: Providers
network: true
overview: 'Shmoop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, EdTech, Learning, K-12, and Digital Tools.


  Shmoop''s developer surface includes support, signup flow, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Shmoop Plans Pricing
  plan_count: 3
  slug: shmoop-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 19.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 46.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shmoop Domain Security
  slug: shmoop-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: shmoop
tags:
- Education
- EdTech
- Learning
- K-12
- Digital Tools
website: https://www.shmoop.com
---
