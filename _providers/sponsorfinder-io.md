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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/sponsorfinder-io/plans/sponsorfinder-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sponsorfinder-io-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/sponsorfinder-io/hosts/sponsorfinder-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sponsorfinder-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/sponsorfinder-io/vendors/sponsorfinder-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sponsorfinder-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sponsorfinder.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sponsorfinder.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sponsorfinder.io/pricing
- group: start
  title: ''
  type: Login
  url: https://www.sponsorfinder.io/login
- group: auth
  href: https://artifacts.apis.io/sponsorfinder-io/security/sponsorfinder-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sponsorfinder-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sponsorfinder.io/
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found at the provider's API host.
  evidence:
  - status: 404
    url: https://api.sponsorfinder.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Sponsor Finder helps job seekers and employers discover UK and Netherlands companies that sponsor work visas, providing searchable data and tools to match talent with visa‑sponsoring opportunities across industries.
image: https://www.sponsorfinder.io/_og/d/c_HomePage,s_3fyz_CXwAnYE0F2i.png
layout: provider
modified: '2026-11-25'
name: Sponsor Finder
nav: Providers
network: true
overview: 'Sponsor Finder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Immigration and AI Assistant.


  Sponsor Finder''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: Sponsor Finder Plans Pricing
  plan_count: 2
  slug: sponsorfinder-io-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 17.9
      score: 8.5
      weight: 0.15
    base: 14.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.16
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sponsor Finder Domain Security
  slug: sponsorfinder-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sponsorfinder-io
tags:
- Immigration
- AI Assistant
website: https://sponsorfinder.io/
---
