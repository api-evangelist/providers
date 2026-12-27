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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: FRATE Agentic Access
  operation_count: 1
  slug: frate-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Returns API for merchants to manage product returns.
  name: Frate Returns API
  slug: frate-returns-api
artifact_total: 6
asyncapis:
- description: ''
  name: Frate Webhooks
  slug: frate-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/frate/agentic-access/frate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/frate-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/frate/plans/frate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frate-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/frate/rules/frate-rules.yml
  title: ''
  type: Spectral
  url: rules/frate-rules.yml
- group: agent
  href: https://artifacts.apis.io/frate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/frate/asyncapi/frate-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/frate-webhooks.yml
- group: design
  href: https://artifacts.apis.io/frate/conformance/frate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/frate/llms/frate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frate-llms.txt
- group: other
  href: https://artifacts.apis.io/frate/a2a/frate-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/frate-a2a.yml
- group: agent
  href: https://artifacts.apis.io/frate/well-known/frate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/frate-well-known.yml
- group: other
  href: https://artifacts.apis.io/frate/hosts/frate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frate-hosts.yml
- group: other
  href: https://artifacts.apis.io/frate/vendors/frate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frate-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.frate.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.frate.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.frate.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.frate.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.frate.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.frate.com/guides/getting-started/setup-guide
- group: docs
  title: ''
  type: Documentation
  url: https://docs.frate.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.frate.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/frate/security/frate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.frate.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.frate.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.frate.com/.well-known/skills/index.json
created: '2026-12-02'
description: Frate is a Toronto‑based startup offering an AI‑powered returns portal that streamlines product returns, exchanges and refunds for e‑commerce merchants. By enabling peer‑to‑peer returns and automated exchange workflows, Frate reduces reverse‑logistics costs, improves sustainability and enhances the customer experience. The platform integrates with Shopify and other storefronts, providing customizable branding, fraud reduction tools and analytics to help retailers retain revenue and protect margins.
image: https://cdn.sanity.io/images/7d0ti7c8/production/96ab07a91e432a3e573f820699c9c6f28de431e1-1200x630.jpg?w=1200&h=630
layout: provider
modified: '2026-12-02'
name: FRATE
nav: Providers
network: true
overview: 'FRATE is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Returns, E-Commerce, Artificial Intelligence, and Software-as-a-Service.


  The FRATE catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  FRATE''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, API reference, and 17 more developer resources.'
plans:
- name: FRATE Plans Pricing
  plan_count: 2
  slug: frate-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: FRATE API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: frate-rules
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 36.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.67
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 41.2
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.7
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frate/frate-2026-12-08T210922.png
security:
- kind: domain-security
  name: FRATE Domain Security
  slug: frate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: frate
tags:
- Company
- Returns
- E-Commerce
- Artificial Intelligence
- Software-as-a-Service
website: https://www.frate.com/
---
