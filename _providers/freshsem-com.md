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
    agent_card: flavored
    agent_skills: false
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
  score: 3.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Fresh SEM Agentic Access
  operation_count: 1
  slug: freshsem-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: 'The same simple checkout used by people and agents: create an order, send exact USDC to Fresh SEM''s static receiving address, then check payment status or submit a transact'
  name: Fresh SEM Backlink Checkout API
  slug: fresh-sem-backlink-checkout-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/freshsem-com/agentic-access/freshsem-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freshsem-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/freshsem-com/rules/freshsem-com-rules.yml
  title: ''
  type: Spectral
  url: rules/freshsem-com-rules.yml
- group: design
  href: https://artifacts.apis.io/freshsem-com/conformance/freshsem-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freshsem-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freshsem-com/llms/freshsem-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freshsem-com-llms.txt
- group: other
  href: https://artifacts.apis.io/freshsem-com/a2a/freshsem-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/freshsem-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/freshsem-com/hosts/freshsem-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freshsem-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/freshsem-com/security/freshsem-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freshsem-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freshsem.com/
- group: company
  title: ''
  type: Blog
  url: https://freshsem.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freshsem.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freshsem.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://freshsem.com/contact
- group: company
  title: ''
  type: About
  url: https://freshsem.com/about
created: '2026-11-08'
description: Fresh SEM is a performance‑driven digital marketing and web design agency that helps businesses achieve measurable growth through lead generation, PPC advertising, SEO, backlink building, and website design. The company emphasizes data‑driven strategies, creative execution, and measurable results to improve online visibility and drive high‑quality leads for clients worldwide.
image: https://freshsem.com/art/card1.png
layout: provider
modified: '2026-11-08'
name: Fresh SEM
nav: Providers
network: true
overview: 'Fresh SEM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Lead Generation, Digital Marketing, and SEO.


  The Fresh SEM catalog on APIs.io includes 1 Spectral governance ruleset.


  Fresh SEM''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Fresh SEM API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: freshsem-com-rules
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 13.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.24
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freshsem-com/freshsem-com-2026-12-08T210840.png
security:
- kind: domain-security
  name: Fresh SEM Domain Security
  slug: freshsem-com-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: freshsem-com
tags:
- Company
- Marketing
- Lead Generation
- Digital Marketing
- SEO
- PPC
website: https://freshsem.com/
---
