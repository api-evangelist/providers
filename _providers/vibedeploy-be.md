---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  href: https://artifacts.apis.io/vibedeploy-be/plans/vibedeploy-be-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vibedeploy-be-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/vibedeploy-be/llms/vibedeploy-be-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vibedeploy-be-llms.txt
- group: other
  href: https://artifacts.apis.io/vibedeploy-be/hosts/vibedeploy-be-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vibedeploy-be-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://vibedeploy.be/status
- group: auth
  href: https://artifacts.apis.io/vibedeploy-be/security/vibedeploy-be-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibedeploy-be-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vibedeploy.be/
- group: commercial
  title: ''
  type: Pricing
  url: https://vibedeploy.be/pricing
- group: company
  title: ''
  type: Blog
  url: https://vibedeploy.be/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vibedeploy.be/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vibedeploy.be/privacy
- group: operate
  title: ''
  type: Support
  url: https://vibedeploy.be/support
coverage:
  checked: '2026-11-28'
  detail: Documentation pages are JavaScript‑rendered SPA, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://vibedeploy.be/for
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: VibeDeploy provides AI‑powered website hosting on Belgian infrastructure. It offers a managed deployment layer where AI‑generated sites are published to custom domains with automatic SSL, versioned restores, and a 14‑day free trial. The service is operated by Tnet Comm.V, a Belgian‑registered company, and runs three storefronts (vibedeploy.be, vibedeploy.eu, ai‑hosted.com). VibeDeploy targets companies and developers seeking to ship AI‑built sites quickly and securely across Europe.
image: https://vibedeploy.be/opengraph-image?9bc36f7ebd9948da
layout: provider
modified: '2026-11-28'
name: VibeDeploy
nav: Providers
network: true
overview: 'VibeDeploy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Hosting, Belgium, and Deployment.


  VibeDeploy''s developer surface includes pricing, engineering blog, support, and 8 more developer resources.'
plans:
- name: VibeDeploy Plans Pricing
  plan_count: 3
  slug: vibedeploy-be-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 19.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.25
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VibeDeploy Domain Security
  slug: vibedeploy-be-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vibedeploy-be
tags:
- Company
- Artificial Intelligence
- Hosting
- Belgium
- Deployment
website: https://vibedeploy.be/
---
