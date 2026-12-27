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
- group: other
  href: https://artifacts.apis.io/epsilon-ai-com/hosts/epsilon-ai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epsilon-ai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/epsilon-ai-com/vendors/epsilon-ai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epsilon-ai-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.epsilon-ai.com
- group: auth
  href: https://artifacts.apis.io/epsilon-ai-com/security/epsilon-ai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epsilon-ai-com-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://epsilon.feather.blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.epsilon-ai.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.epsilon-ai.com/tos
- group: other
  title: ''
  type: X
  url: https://twitter.com/epsilon_ai_
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/epsilonai/
created: '2026-12-15'
description: Epsilon (epsilon-ai.com) is a Y Combinator-backed AI search engine for scientific research. It answers research questions with summarized, inline-cited evidence drawn from academic papers, finds publications and patents, extracts information from multiple papers at once, and lets researchers upload, summarize and search their own paper libraries. Its website announces that Epsilon will shut down on April 30, 2026; no public API or developer documentation is published.
image: https://www.epsilon-ai.com/social/banner.png
layout: provider
modified: '2026-12-15'
name: Epsilon
nav: Providers
network: true
overview: 'Epsilon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Search, Scientific Research, and Academic Papers.


  Epsilon''s developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: Epsilon Plans Pricing
  plan_count: 0
  slug: epsilon-ai-com-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Epsilon Rate Limits
  slug: epsilon-ai-com-rate-limits
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 18.4
      score: 9.5
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.35
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Epsilon Domain Security
  slug: epsilon-ai-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: epsilon-ai-com
tags:
- Company
- Artificial Intelligence
- Search
- Scientific Research
- Academic Papers
- Citations
- Literature Review
website: https://www.epsilon-ai.com
---
