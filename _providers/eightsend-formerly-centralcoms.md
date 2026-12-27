---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/eightsend-formerly-centralcoms/integrations/eightsend-formerly-centralcoms-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/eightsend-formerly-centralcoms-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/eightsend-formerly-centralcoms/plans/eightsend-formerly-centralcoms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eightsend-formerly-centralcoms-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eightsend-formerly-centralcoms/changelog/eightsend-formerly-centralcoms-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/eightsend-formerly-centralcoms-changelog.yml
- group: agent
  href: https://artifacts.apis.io/eightsend-formerly-centralcoms/llms/eightsend-formerly-centralcoms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eightsend-formerly-centralcoms-llms.txt
- group: other
  href: https://artifacts.apis.io/eightsend-formerly-centralcoms/hosts/eightsend-formerly-centralcoms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eightsend-formerly-centralcoms-hosts.yml
- group: other
  href: https://artifacts.apis.io/eightsend-formerly-centralcoms/vendors/eightsend-formerly-centralcoms-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eightsend-formerly-centralcoms-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://eightsend.com/guides/how-many-ads-per-week
- group: auth
  href: https://artifacts.apis.io/eightsend-formerly-centralcoms/security/eightsend-formerly-centralcoms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eightsend-formerly-centralcoms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eightsend.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://eightsend.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://app.eightsend.com/changelog
- group: start
  title: ''
  type: SignUp
  url: https://app.eightsend.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.eightsend.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eightsend.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eightsend.com/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/eightsend
coverage:
  checked: '2026-12-15'
  detail: 'Eightsend sells an end-user AI ad-buying product only: eightsend.com, its llms.txt index (15 pages) and the app.eightsend.com changelog name no public API, developer docs, webhooks or MCP server, and OpenAPI/AsyncAPI/GraphQL/MCP discovery on eightsend.com, app.eightsend.com and api.eightsend.com found nothing.'
  evidence:
  - status: 200
    url: https://eightsend.com/
  - status: 200
    url: https://eightsend.com/llms.txt
  - status: 200
    url: https://app.eightsend.com/changelog
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: 'Eightsend (formerly CentralComs, also styled Eight Send) is a Y Combinator-backed AI marketing platform that runs paid advertising for businesses: it researches buyers, plans campaigns, writes and produces static, video and copy ads, launches them on Meta, moves budget within set limits through a media buying agent, and reports results weekly. It also offers a managed service and self-serve plans. No public developer API, API documentation or developer portal is published on eightsend.com.'
image: https://eightsend.com/images/eightsend/favicon.svg
layout: provider
modified: '2026-12-15'
name: Eightsend
nav: Providers
network: true
overview: 'Eightsend is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Marketing, Artificial Intelligence, and Paid Social.


  Eightsend''s developer surface includes changelog, documentation, pricing, signup flow, and 12 more developer resources.'
plans:
- name: Eightsend Plans Pricing
  plan_count: 3
  slug: eightsend-formerly-centralcoms-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Eightsend Rate Limits
  slug: eightsend-formerly-centralcoms-rate-limits
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 21.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.95
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.8
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Eightsend Domain Security
  slug: eightsend-formerly-centralcoms-domain-security
  summary_line: TLSv1.3 · HSTS
slug: eightsend-formerly-centralcoms
tags:
- Company
- Advertising
- Marketing
- Artificial Intelligence
- Paid Social
- Meta Ads
- AI Agents
website: https://eightsend.com/
---
