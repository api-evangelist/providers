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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for ORCA AI HUNT platform, requires authentication to access.
  name: Orca AI Hunt API
  slug: orca-ai-hunt-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/orcaai/llms/orcaai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orcaai-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orca-ai.io/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orca-ai.io/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.orca-ai.io/category/news/
- group: company
  title: ''
  type: Blog
  url: https://www.orca-ai.io/resource-center/blog/
- group: other
  href: https://artifacts.apis.io/orcaai/vendors/orcaai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orcaai-vendors.yml
- group: agent
  href: https://artifacts.apis.io/orcaai/well-known/orcaai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orcaai-well-known.yml
- group: other
  href: https://artifacts.apis.io/orcaai/hosts/orcaai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orcaai-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://www.orca-ai.io
- group: auth
  href: https://artifacts.apis.io/orcaai/security/orcaai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orcaai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://hunt.orcaai.io/api/documentation
coverage:
  checked: '2026-12-18'
  detail: API documentation redirects to a login page requiring authentication.
  evidence:
  - status: 302
    url: https://hunt.orca.ai.io/api/documentation
  reason: auth-required
  state: gated
created: '2026-12-17'
description: Orca AI provides an enhanced situational awareness platform for maritime operations, leveraging AI-powered vision to help crews detect hazards and operational teams gain actionable insights. The platform integrates with ship sensors and external data sources to deliver real-time risk assessments, improving safety and efficiency for commercial vessels, navies, and coast guards.
image: https://www.orca-ai.io/wp-content/uploads/2023/05/orca-social-new.jpg
layout: provider
modified: '2026-12-17'
name: Orcaai
nav: Providers
network: true
overview: 'Orcaai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Maritime, Artificial Intelligence, Safety, and Situational Awareness.


  Orcaai''s developer surface includes engineering blog, documentation, and 9 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 12.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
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
security:
- kind: domain-security
  name: Orcaai Domain Security
  slug: orcaai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orcaai
tags:
- Company
- Maritime
- Artificial Intelligence
- Safety
- Situational Awareness
website: https://www.orca-ai.io
---
