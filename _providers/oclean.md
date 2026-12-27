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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Oclean's platform, exposing GraphQL and MCP endpoints.
  name: Oclean API
  slug: oclean-api
artifact_total: 2
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oclean.com/pages/terms-and-conditions
- group: agent
  href: https://artifacts.apis.io/oclean/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/oclean/llms/oclean-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oclean-llms.txt
- group: agent
  href: https://artifacts.apis.io/oclean/well-known/oclean-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oclean-well-known.yml
- group: other
  href: https://artifacts.apis.io/oclean/hosts/oclean-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oclean-hosts.yml
- group: other
  href: https://artifacts.apis.io/oclean/vendors/oclean-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oclean-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.oclean.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/oclean/security/oclean-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oclean-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oclean.com
- group: company
  title: ''
  type: Blog
  url: https://www.oclean.com/pages/journal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oclean.com/pages/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.oclean.com/pages/contact-us
coverage:
  checked: '2026-12-17'
  detail: Provider's documentation page https://www.oclean.com/api offers no machine‑readable OpenAPI, AsyncAPI, GraphQL schema download or other spec files.
  evidence:
  - status: 200
    url: https://www.oclean.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Oclean, founded in 2016, designs smart oral‑care devices such as electric toothbrushes and water flossers. The company blends technology and thoughtful design to improve daily dental hygiene, offering products like the Oclean X Pro Elite and A10 AirPump. It operates primarily in the US market, providing a website with product details, support, privacy policy, and company story.
image: https://www.oclean.com/cdn/shop/files/1200x628_9aebd5e0-04c1-4afa-9cc8-8f851d756fbc.jpg?height=630&v=1705657893&width=1200
layout: provider
modified: '2026-12-17'
name: Oclean
nav: Providers
network: true
overview: 'Oclean is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Oral Care, Electric Toothbrush, Water Flosser, and Consumer Products.


  Oclean''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 11.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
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
    developer_ergonomics: 8.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oclean Domain Security
  slug: oclean-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oclean
tags:
- Company
- Smart Oral Care
- Electric Toothbrush
- Water Flosser
- Consumer Products
website: https://www.oclean.com
---
