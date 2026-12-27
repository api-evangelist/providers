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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 19.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Fig provides an SEO and AEO platform with tools and guides accessible via its documentation site.
  name: Fig API
  slug: fig-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/figaeo-com/plans/figaeo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/figaeo-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/figaeo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/figaeo-com/authentication/figaeo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/figaeo-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/figaeo-com/llms/figaeo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/figaeo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/figaeo-com/well-known/figaeo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/figaeo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/figaeo-com/hosts/figaeo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/figaeo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/figaeo-com/vendors/figaeo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/figaeo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://figaeo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://figaeo.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://figaeo.com/guides
- group: auth
  href: https://artifacts.apis.io/figaeo-com/security/figaeo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/figaeo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://figaeo.com/
coverage:
  checked: '2026-11-07'
  detail: Documentation pages are rendered with JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://figaeo.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-07'
description: Fig provides agents with a specialized platform to improve SEO and AEO outcomes. It offers a one-time $20 tool that enables research, optimization, and deployment of SEO strategies without recurring fees. The service includes automated insights, actionable recommendations, and integration capabilities for agents to streamline their workflow and deliver measurable search performance improvements for their clients.
image: https://figaeo.com/fig-logo.png
layout: provider
modified: '2026-11-07'
name: Fig
nav: Providers
network: true
overview: 'Fig is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Answer Engine Optimization, Marketing, Automation, and Software-as-a-Service.


  Fig''s developer surface includes authentication, documentation, and 10 more developer resources.'
plans:
- name: Fig Plans Pricing
  plan_count: 1
  slug: figaeo-com-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 18.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.69
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Fig Authentication
  slug: figaeo-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fig Domain Security
  slug: figaeo-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: figaeo-com
tags:
- SEO
- Answer Engine Optimization
- Marketing
- Automation
- Software-as-a-Service
- Company
website: https://figaeo.com/
---
