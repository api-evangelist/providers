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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/oma-care/hosts/oma-care-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oma-care-hosts.yml
- group: other
  href: https://artifacts.apis.io/oma-care/vendors/oma-care-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oma-care-vendors.yml
- group: auth
  href: https://artifacts.apis.io/oma-care/security/oma-care-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oma-care-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.omacare.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.omacare.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.omacare.com/terms/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oma-care1/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/omacare
coverage:
  checked: '2026-12-23'
  detail: omacare.com is a single-page site for a home healthcare operator (RestAssured MD Inc.) with only privacy and terms pages and no docs or developer link, and api.omacare.com serves an unmodified "Create Next App" starter page rather than an API.
  evidence:
  - status: 200
    url: https://www.omacare.com/
  - status: 200
    url: https://api.omacare.com/
  - status: 200
    url: https://github.com/omacare
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Oma Care (legal entity RestAssured MD Inc.) is a Y Combinator-backed, AI-native home healthcare company that builds and operates home health agencies and the technology behind them. It pairs skilled nurses with trained family caregivers to care for patients at home, starting with medically complex children, and builds AI into agency operations to reduce administrative work. Its care network includes Home Heart, a pediatric home healthcare provider in Florida. Oma Care publishes no public API or developer program.
image: https://www.omacare.com/social.png
layout: provider
modified: '2026-12-23'
name: Oma Care
nav: Providers
network: true
overview: Oma Care is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Home Care, Pediatrics, and Artificial Intelligence.
plans:
- name: Oma Care Plans Pricing
  plan_count: 0
  slug: oma-care-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Oma Care Rate Limits
  slug: oma-care-rate-limits
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 12.1
      score: 6.5
      weight: 0.15
    base: 8.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oma Care Domain Security
  slug: oma-care-domain-security
  summary_line: TLSv1.3 · DMARC
slug: oma-care
tags:
- Company
- Healthcare
- Home Care
- Pediatrics
- Artificial Intelligence
- Y Combinator
website: https://www.omacare.com
---
