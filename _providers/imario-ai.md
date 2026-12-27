---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Synthetic audience generation API documented at iMario docs.
  name: iMario API
  slug: imario-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/imario-ai/plans/imario-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imario-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/imario-ai/authentication/imario-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/imario-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/imario-ai/llms/imario-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imario-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/imario-ai/hosts/imario-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imario-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/imario-ai/vendors/imario-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imario-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imario.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imario.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://imario.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://imario.ai/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://imario.ai/docs/resources/changelog
- group: company
  title: ''
  type: Blog
  url: https://imario.ai/blog
- group: auth
  href: https://artifacts.apis.io/imario-ai/security/imario-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imario-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imario.ai/
coverage:
  checked: '2026-11-12'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://imario.ai/docs/getting-started/overview
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: iMario provides synthetic audiences built from real people, leveraging your own customer data combined with data from 5.5 billion individuals across 61 markets. The platform enables marketers and product teams to ask anyone anything before decisions, delivering calibrated, privacy‑safe audience segments for targeting, testing, and insights.
image: https://imario.ai/og-image-v3.jpg
layout: provider
modified: '2026-11-12'
name: iMario
nav: Providers
network: true
overview: 'iMario is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Synthetic Audiences, Marketing, and Data.


  iMario''s developer surface includes authentication, pricing, documentation, changelog, engineering blog, and 8 more developer resources.'
plans:
- name: iMario Plans Pricing
  plan_count: 7
  slug: imario-ai-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 23.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.02
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imario-ai/imario-ai-2026-12-08T220135.png
security:
- kind: authentication
  name: iMario Authentication
  slug: imario-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: iMario Domain Security
  slug: imario-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imario-ai
tags:
- Company
- Artificial Intelligence
- Synthetic Audiences
- Marketing
- Data
website: https://imario.ai/
---
