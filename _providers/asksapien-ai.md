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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/asksapien-ai/llms/asksapien-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asksapien-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/asksapien-ai/well-known/asksapien-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/asksapien-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/asksapien-ai/hosts/asksapien-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asksapien-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/asksapien-ai/vendors/asksapien-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asksapien-ai-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.asksapien.ai/blog/pricing-research-tools
- group: auth
  href: https://artifacts.apis.io/asksapien-ai/security/asksapien-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asksapien-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.asksapien.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.asksapien.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AskSapien
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.asksapien.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.asksapien.ai/privacy
created: '2026-12-09'
description: 'Sapien is a Y Combinator-backed AI market research company (asksapien.ai). It builds synthetic populations: simulated audiences grounded in purchase histories, behavioral data, demographics, surveys and public conversations, which customers can question to predict responses to products, prices and campaigns. Teams run surveys, qualitative interviews and comparison tests against the same simulated audience and receive interactive reports. Sapien does not publish a public developer API or documentation; its product is accessed through a web application.'
image: https://www.asksapien.ai/media/sapien-social-20260910.jpg
layout: provider
modified: '2026-12-09'
name: Sapien
nav: Providers
network: true
overview: 'Sapien is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Market Research, Artificial Intelligence, Synthetic Data, and Consumer Insights.


  Sapien''s developer surface includes pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Sapien Plans Pricing
  plan_count: 0
  slug: asksapien-ai-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Sapien Rate Limits
  slug: asksapien-ai-rate-limits
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.04
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sapien Domain Security
  slug: asksapien-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: asksapien-ai
tags:
- Company
- Market Research
- Artificial Intelligence
- Synthetic Data
- Consumer Insights
- Surveys
- Y Combinator
website: https://www.asksapien.ai/
---
