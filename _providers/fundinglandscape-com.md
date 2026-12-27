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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to funding opportunity data as described on the website. No public machine‑readable contract was found.
  name: Funding Landscape API
  slug: funding-landscape-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/fundinglandscape-com/plans/fundinglandscape-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fundinglandscape-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fundinglandscape-com/llms/fundinglandscape-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fundinglandscape-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fundinglandscape-com/well-known/fundinglandscape-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fundinglandscape-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fundinglandscape-com/hosts/fundinglandscape-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fundinglandscape-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fundinglandscape-com/vendors/fundinglandscape-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fundinglandscape-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://fundinglandscape.com/trust/freshness
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fundinglandscape.com/terms
- group: start
  title: ''
  type: Sandbox
  url: https://fundinglandscape.com/grants/playground/ohio
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fundinglandscape.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://fundinglandscape.com/pricing
- group: start
  title: ''
  type: Login
  url: https://fundinglandscape.com/signin
- group: auth
  href: https://artifacts.apis.io/fundinglandscape-com/security/fundinglandscape-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fundinglandscape-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fundinglandscape.com/
created: '2026-11-08'
description: Funding Landscape helps organizations find open grants and funding opportunities they can apply to now. It aggregates federal, state, foundation, and nonprofit funding programs, providing searchable, up-to-date listings of SBIR, STTR, DOE, EPA, and other grants. Updated daily, the platform aims to democratize access to public funding resources for businesses, researchers, and NGOs.
image: https://fundinglandscape.com/opengraph-image?90ba93ee341ce434
layout: provider
modified: '2026-11-08'
name: Funding Landscape
nav: Providers
network: true
overview: 'Funding Landscape is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Funding, Grants, Open Data, and Non-Profit.


  Funding Landscape''s developer surface includes sandbox, pricing, and 11 more developer resources.'
plans:
- name: Funding Landscape Plans Pricing
  plan_count: 4
  slug: fundinglandscape-com-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 13.3
      score: 19.8
      weight: 0.15
    base: 21.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fundinglandscape-com/fundinglandscape-com-2026-12-08T211039.png
security:
- kind: domain-security
  name: Funding Landscape Domain Security
  slug: fundinglandscape-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: fundinglandscape-com
tags:
- Company
- Funding
- Grants
- Open Data
- Non-Profit
website: https://fundinglandscape.com/
---
