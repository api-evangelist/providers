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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://familyguy.co.uk/about/
- group: agent
  href: https://artifacts.apis.io/familyguy-co-uk/llms/familyguy-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/familyguy-co-uk-llms.txt
- group: auth
  href: https://artifacts.apis.io/familyguy-co-uk/well-known/familyguy-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/familyguy-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/familyguy-co-uk/well-known/familyguy-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/familyguy-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/familyguy-co-uk/hosts/familyguy-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/familyguy-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/familyguy-co-uk/vendors/familyguy-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/familyguy-co-uk-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://familyguy.co.uk/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://familyguy.co.uk/changelog/
- group: auth
  href: https://artifacts.apis.io/familyguy-co-uk/security/familyguy-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/familyguy-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/familyguy-co-uk/security/familyguy-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/familyguy-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://familyguy.co.uk/
- group: other
  title: ''
  type: Sitemap
  url: https://familyguy.co.uk/sitemap-index.xml
- group: agent
  title: ''
  type: LLMs
  url: https://familyguy.co.uk/llms.txt
- group: other
  title: ''
  type: ApiCatalog
  url: https://familyguy.co.uk/.well-known/api-catalog
- group: other
  title: ''
  type: AiCatalog
  url: https://familyguy.co.uk/.well-known/ai-catalog.json
- group: agent
  title: ''
  type: McpServerCard
  url: https://familyguy.co.uk/.well-known/mcp/server-card.json
- group: agent
  title: ''
  type: AgentSkills
  url: https://familyguy.co.uk/.well-known/agent-skills/index.json
- group: other
  title: ''
  type: Feed
  url: https://familyguy.co.uk/feed.xml
- group: company
  title: ''
  type: NewsFeed
  url: https://familyguy.co.uk/news/feed.xml
coverage:
  checked: '2026-11-07'
  detail: The provider's website offers data but no publicly available OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://familyguy.co.uk/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Family Guy Episode Database is an unofficial, independent site that provides detailed information on every Family Guy episode, including story summaries, air dates, credits, voice actors, characters, timelines, and factual data. It serves fans and researchers seeking comprehensive episode-level data without any commercial affiliation. The site also offers search functionality and links to related media resources.
image: https://familyguy.co.uk/og/default.jpg
layout: provider
modified: '2026-11-07'
name: Family Guy Episode Database
nav: Providers
network: true
overview: 'Family Guy Episode Database is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Entertainment, Television, Database, and Community.


  Family Guy Episode Database''s developer surface includes changelog and 18 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 10.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 58.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Family Guy Episode Database Domain Security
  slug: familyguy-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Family Guy Episode Database Vulnerability Disclosure
  slug: familyguy-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: familyguy-co-uk
tags:
- Entertainment
- Television
- Database
- Community
website: https://familyguy.co.uk/
---
