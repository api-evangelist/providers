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
- description: API for MDisrupt platform (details not publicly documented).
  name: Platform API
  slug: platform-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mdisrupt/plans/mdisrupt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mdisrupt-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mdisrupt/well-known/mdisrupt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mdisrupt-well-known.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.mdisrupt.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mdisrupt.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mdisrupt.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://mdisrupt.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://mdisrupt.com/news/
- group: company
  title: ''
  type: Blog
  url: https://mdisrupt.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MDisrupt
- group: other
  href: https://artifacts.apis.io/mdisrupt/hosts/mdisrupt-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mdisrupt-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mdisrupt/security/mdisrupt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mdisrupt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mdisrupt.com/
coverage:
  checked: '2026-12-19'
  detail: All attempted OpenAPI URLs on https://api.mdisrupt.com returned 401, and no spec was published.
  evidence:
  - status: 401
    url: https://api.mdisrupt.com/openapi.json
  - status: 401
    url: https://api.mdisrupt.com/openapi.yaml
  - status: 401
    url: https://api.mdisrupt.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: MDisrupt is an AI‑powered health expert marketplace that connects healthcare innovators with vetted, on‑demand specialists. The platform offers fast, flexible access to top‑tier professionals across clinical, regulatory, and technology domains, enabling bold projects to accelerate with expert guidance.
image: https://mdisrupt.com/wp-content/uploads/2025/08/HomepageSocial.jpg
layout: provider
modified: '2026-12-15'
name: MDisrupt
nav: Providers
network: true
overview: 'MDisrupt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Marketplace, Artificial Intelligence, Experts, and Healthcare.


  MDisrupt''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: MDisrupt Plans Pricing
  plan_count: 6
  slug: mdisrupt-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 12.1
      score: 15.9
      weight: 0.15
    base: 18.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.02
  coverage:
    artifact_dirs: 7
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 17.2
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MDisrupt Domain Security
  slug: mdisrupt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mdisrupt
tags:
- Health
- Marketplace
- Artificial Intelligence
- Experts
- Healthcare
website: https://mdisrupt.com/
---
