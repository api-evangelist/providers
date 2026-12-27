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
- description: Naano is the B2B creator marketplace for LinkedIn and X, offering managed campaigns, creator booking, and measurement tools.
  name: Naano API
  slug: naano-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/naano-com/plans/naano-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/naano-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/naano-com/llms/naano-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/naano-com-llms.txt
- group: other
  href: https://artifacts.apis.io/naano-com/hosts/naano-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/naano-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/naano-com/vendors/naano-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/naano-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://naano.com/help/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://naano.com/docs/integrations/attio
- group: start
  title: ''
  type: SignUp
  url: https://naano.com/register?role=saas
- group: auth
  href: https://artifacts.apis.io/naano-com/security/naano-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naano-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://naano.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://naano.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://naano.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://naano.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://naano.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://naano.com/terms
coverage:
  checked: '2026-11-19'
  detail: Documentation pages are JavaScript-rendered and no machine-readable spec was found.
  evidence:
  - status: 200
    url: https://naano.com/docs/integrations/attio
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Naano is a B2B creator marketplace that connects companies with vetted LinkedIn and X creators. It enables brands to run managed campaigns, book creators at their price per post, and measure results, offering tools, pricing plans, case studies, and a blog to help businesses scale through creator‑led growth.
image: https://naano.com/opengraph-image?v=4
layout: provider
modified: '2026-11-19'
name: Naano
nav: Providers
network: true
overview: 'Naano is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Creator Marketplace, B2B Marketing, LinkedIn Campaigns, Influencer Marketing, and Revenue Operations.


  Naano''s developer surface includes getting-started guide, documentation, signup flow, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Naano Plans Pricing
  plan_count: 2
  slug: naano-com-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 22.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.83
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Naano Domain Security
  slug: naano-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: naano-com
tags:
- Creator Marketplace
- B2B Marketing
- LinkedIn Campaigns
- Influencer Marketing
- Revenue Operations
website: https://naano.com/
---
