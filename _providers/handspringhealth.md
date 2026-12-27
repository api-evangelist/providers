---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 1
apis:
- description: API documentation for Handspringhealth services, referenced from the pricing page.
  name: Handspringhealth API
  slug: handspringhealth-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/handspringhealth/plans/handspringhealth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/handspringhealth-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/handspringhealth/hosts/handspringhealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/handspringhealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/handspringhealth/vendors/handspringhealth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/handspringhealth-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.handspringhealth.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.handspringhealth.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.handspringhealth.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.handspringhealth.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.handspringhealth.com/blog
- group: auth
  href: https://artifacts.apis.io/handspringhealth/security/handspringhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/handspringhealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.handspringhealth.com
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at api.handspringhealth.com.
  evidence:
  - status: 404
    url: https://api.handspringhealth.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Handspring Health provides therapy services for children and young adults, offering treatment for anxiety, depression, ADHD, OCD, and trauma. The company focuses on a collaborative approach involving therapists, parent coaching, and partnerships with schools and pediatricians. Their platform includes online therapy options, insurance support, and resources for families across multiple states.
layout: provider
modified: '2026-12-03'
name: Handspringhealth
nav: Providers
network: true
overview: 'Handspringhealth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Therapy, Mental Health, Children, and Young Adults.


  Handspringhealth''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Handspringhealth Plans Pricing
  plan_count: 4
  slug: handspringhealth-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 18.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.65
  coverage:
    artifact_dirs: 11
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/handspringhealth/handspringhealth-2026-12-08T213831.png
security:
- kind: domain-security
  name: Handspringhealth Domain Security
  slug: handspringhealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: handspringhealth
tags:
- Company
- Therapy
- Mental Health
- Children
- Young Adults
website: https://www.handspringhealth.com
---
