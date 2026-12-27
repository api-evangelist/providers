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
- description: API reference page for Pragma Vision (no machine-readable spec found)
  name: Pragma Vision API
  slug: pragma-vision-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pragma-vision/plans/pragma-vision-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pragma-vision-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pragma-vision/llms/pragma-vision-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pragma-vision-llms.txt
- group: agent
  href: https://artifacts.apis.io/pragma-vision/well-known/pragma-vision-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pragma-vision-well-known.yml
- group: other
  href: https://artifacts.apis.io/pragma-vision/hosts/pragma-vision-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pragma-vision-hosts.yml
- group: other
  href: https://artifacts.apis.io/pragma-vision/vendors/pragma-vision-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pragma-vision-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://pragma.vision/register
- group: auth
  href: https://artifacts.apis.io/pragma-vision/security/pragma-vision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pragma-vision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pragma.vision/
- group: start
  title: ''
  type: GettingStarted
  url: https://pragma.vision/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pragma.vision/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pragma.vision/privacy
coverage:
  checked: '2026-11-21'
  detail: The API reference page https://pragma.vision/api/ returns 404 and no OpenAPI or other spec was discoverable.
  evidence:
  - status: 404
    url: https://pragma.vision/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Pragma Vision is a technology observatory and strategic foresight platform that aggregates signals across thousands of technologies, disciplines, and domains. It provides evidence‑backed readiness assessments, curated articles, books, and methodology to help organizations see emerging trends, evaluate readiness, and make disciplined forecasts about how technology will reshape the world.
image: https://pragma.vision/og-card.png
layout: provider
modified: '2026-11-21'
name: Pragma Vision
nav: Providers
network: true
overview: 'Pragma Vision is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Technology, Observability, Foresight, Analytics, and Company.


  Pragma Vision''s developer surface includes signup flow, getting-started guide, and 9 more developer resources.'
plans:
- name: Pragma Vision Plans Pricing
  plan_count: 3
  slug: pragma-vision-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 19.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: Pragma Vision Domain Security
  slug: pragma-vision-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pragma-vision
tags:
- Technology
- Observability
- Foresight
- Analytics
- Company
website: https://pragma.vision/
---
