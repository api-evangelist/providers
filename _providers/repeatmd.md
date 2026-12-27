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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for RepeatMD services.
  name: RepeatMD API
  slug: repeatmd-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.repeatmd.com/
- group: agent
  href: https://artifacts.apis.io/repeatmd/well-known/repeatmd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/repeatmd-well-known.yml
- group: other
  href: https://artifacts.apis.io/repeatmd/hosts/repeatmd-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/repeatmd-hosts.yml
- group: other
  href: https://artifacts.apis.io/repeatmd/vendors/repeatmd-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/repeatmd-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://repeatmd.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://repeatmd.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://repeatmd.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://repeatmd.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.api.repeatmd.com/repeatmd-api-documentation/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api.repeatmd.com/
- group: auth
  href: https://artifacts.apis.io/repeatmd/security/repeatmd-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/repeatmd-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/repeatmd/security/repeatmd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/repeatmd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://repeatmd.com
coverage:
  checked: '2026-12-20'
  detail: Docs are public but no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 404
    url: https://docs.api.repeatmd.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: RepeatMD provides an AI‑powered rewards and e‑commerce platform for aesthetic and wellness practices. Their software combines loyalty rewards, AI treatment advisors, membership programs, patient financing and a branded app store to help clinics grow revenue while improving patient engagement. Headquartered in Houston and New York City, RepeatMD serves thousands of practices across the US and Canada, handling millions of patients and billions in generated revenue.
image: https://assets.repeatmd.com/f/1019051/500x281/82202c33d0/nav-teaser.jpg
layout: provider
modified: '2026-12-20'
name: RepeatMD
nav: Providers
network: true
overview: 'RepeatMD is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Rewards, and E-Commerce.


  RepeatMD''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 9 more developer resources.'
plans:
- name: RepeatMD Plans Pricing
  plan_count: 0
  slug: repeatmd-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 12.1
      score: 16.8
      weight: 0.15
    base: 18.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 0.0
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
    regime: Health
    regime_id: health
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RepeatMD Domain Security
  slug: repeatmd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: RepeatMD Trust Center
  slug: repeatmd-trust-center
  summary_line: SOC 2
slug: repeatmd
tags:
- Company
- Artificial Intelligence
- Healthcare
- Rewards
- E-Commerce
website: https://repeatmd.com
---
