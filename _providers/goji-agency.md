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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/goji-agency/plans/goji-agency-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goji-agency-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/goji-agency/llms/goji-agency-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goji-agency-llms.txt
- group: agent
  href: https://artifacts.apis.io/goji-agency/well-known/goji-agency-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goji-agency-well-known.yml
- group: other
  href: https://artifacts.apis.io/goji-agency/hosts/goji-agency-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goji-agency-hosts.yml
- group: other
  href: https://artifacts.apis.io/goji-agency/vendors/goji-agency-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goji-agency-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goji.agency/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goji.agency/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://goji.agency/pricing
- group: auth
  href: https://artifacts.apis.io/goji-agency/security/goji-agency-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goji-agency-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goji.agency/
coverage:
  checked: '2026-11-10'
  detail: The provider's website and API hosts return 404 for standard OpenAPI URLs, and no machine-readable specification is published.
  evidence:
  - status: 404
    url: https://goji.agency/openapi.json
  - status: 404
    url: https://api.goji.agency/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: GOJI is an Australian digital agency based in Melbourne, offering SEO, branding, web development, AI visibility, and digital marketing services. They design brands, build websites, run search, and ship AI automations, aiming to help businesses look as good as they are and last long. Their portfolio includes work with Sanity, Webflow, and Shopify platforms, and they publish the Australian AI Visibility Index and AltIndex platform.
image: https://goji.agency/assets/GOJI-Digital-Agency-Team-OG.jpg
layout: provider
modified: '2026-11-10'
name: GOJI
nav: Providers
network: true
overview: 'GOJI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Agency, SEO, Branding, and Artificial Intelligence.


  GOJI''s developer surface includes pricing and 9 more developer resources.'
plans:
- name: GOJI Plans Pricing
  plan_count: 2
  slug: goji-agency-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 14.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.98
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goji-agency/goji-agency-2026-12-08T212742.png
security:
- kind: domain-security
  name: GOJI Domain Security
  slug: goji-agency-domain-security
  summary_line: TLSv1.3 · DMARC
slug: goji-agency
tags:
- Company
- Digital Agency
- SEO
- Branding
- Artificial Intelligence
- Web Development
website: https://goji.agency/
---
