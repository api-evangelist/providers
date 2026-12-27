---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: InvestorLists VC provides a platform for venture capital firms to manage investor lists and communications.
  name: InvestorLists VC API
  slug: investorlists-vc-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/investorlists-vc/plans/investorlists-vc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/investorlists-vc-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/investorlists-vc/llms/investorlists-vc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/investorlists-vc-llms.txt
- group: agent
  href: https://artifacts.apis.io/investorlists-vc/well-known/investorlists-vc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/investorlists-vc-well-known.yml
- group: other
  href: https://artifacts.apis.io/investorlists-vc/hosts/investorlists-vc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/investorlists-vc-hosts.yml
- group: other
  href: https://artifacts.apis.io/investorlists-vc/vendors/investorlists-vc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/investorlists-vc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/investorlists-vc/security/investorlists-vc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/investorlists-vc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://investorlists.vc/
- group: commercial
  title: ''
  type: Pricing
  url: https://investorlists.vc/pricing
- group: company
  title: ''
  type: Blog
  url: https://investorlists.vc/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://investorlists.vc/terms-of-service-and-privacy-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://investorlists.vc/terms-of-service-and-privacy-policy
coverage:
  checked: '2026-11-12'
  detail: Documentation pages are JavaScript‑rendered and no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract was found.
  evidence:
  - status: 200
    url: https://investorlists.vc/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: InvestorLists.vc provides a verified US VC and startup investor database, offering AI‑assisted fundraising tools. The platform lists 8,400 firms, 16,300 decision‑makers, and verified emails, updated daily from SEC filings and news. Users can search, export contacts, and leverage an AI agent within Claude, ChatGPT or Cursor to generate outreach messages. Pricing starts at $497 per year for full access.
image: https://investorlists.vc/og-default.png
layout: provider
modified: '2026-11-12'
name: InvestorLists.vc
nav: Providers
network: true
overview: 'InvestorLists.vc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Venture Capital, Startups, Database, Artificial Intelligence, and Investor.


  InvestorLists.vc''s developer surface includes pricing, engineering blog, and 9 more developer resources.'
plans:
- name: InvestorLists.vc Plans Pricing
  plan_count: 2
  slug: investorlists-vc-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 15.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.11
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/investorlists-vc/investorlists-vc-2026-12-08T221058.png
security:
- kind: domain-security
  name: InvestorLists.vc Domain Security
  slug: investorlists-vc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: investorlists-vc
tags:
- Venture Capital
- Startups
- Database
- Artificial Intelligence
- Investor
website: https://investorlists.vc/
---
