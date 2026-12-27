---
access_model:
  confidence: medium
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/unibiointelligence-com/plans/unibiointelligence-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unibiointelligence-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/unibiointelligence-com/authentication/unibiointelligence-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unibiointelligence-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/unibiointelligence-com/llms/unibiointelligence-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unibiointelligence-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/unibiointelligence-com/well-known/unibiointelligence-com-biologics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unibiointelligence-com-biologics-security.txt
- group: agent
  href: https://artifacts.apis.io/unibiointelligence-com/well-known/unibiointelligence-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unibiointelligence-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/unibiointelligence-com/hosts/unibiointelligence-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unibiointelligence-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://unibiointelligence.com/security/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unibio-intelligence
- group: auth
  href: https://artifacts.apis.io/unibiointelligence-com/security/unibiointelligence-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unibiointelligence-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unibiointelligence-com/security/unibiointelligence-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unibiointelligence-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unibiointelligence.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unibiointelligence.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.unibiointelligence.com/ubi-mcp-servers/install
- group: start
  title: ''
  type: GettingStarted
  url: https://unibiointelligence.com/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://unibiointelligence.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://unibiointelligence.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://docs.unibiointelligence.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unibiointelligence.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unibiointelligence.com/privacy-policy/
coverage:
  checked: '2026-11-27'
  detail: Documentation pages return HTML without any OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.unibiointelligence.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: UniBio Intelligence, founded in 2025 in Bar Harbor, Maine, provides computational infrastructure for biologics research. Their platform connects mechanistic models, scientific tools, and curated biomedical data through Ubi Biologics and UbiMCP, enabling scientists to explore, simulate, and integrate data via APIs or AI clients. They offer hosted workspaces for PK/PD, PBPK, TMDD, and QSP modeling, along with open-source tools BioMed MCP and QSPQuest, supporting both web‑based and local execution for drug discovery and development.
image: https://unibiointelligence.com/social-card.png
layout: provider
modified: '2026-11-27'
name: UniBio Intelligence
nav: Providers
network: true
overview: 'UniBio Intelligence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biologics, Computational Infrastructure, Data Integration, and Modeling.


  UniBio Intelligence''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, support, and 12 more developer resources.'
plans:
- name: UniBio Intelligence Plans Pricing
  plan_count: 4
  slug: unibiointelligence-com-plans-pricing
random_paper: 37
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 26.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.97
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: UniBio Intelligence Authentication
  slug: unibiointelligence-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: UniBio Intelligence Domain Security
  slug: unibiointelligence-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: UniBio Intelligence Vulnerability Disclosure
  slug: unibiointelligence-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: unibiointelligence-com
tags:
- Company
- Biologics
- Computational Infrastructure
- Data Integration
- Modeling
website: https://unibiointelligence.com/
---
