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
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/neuralcosmology-com/security/neuralcosmology-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/neuralcosmology-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/neuralcosmology-com/mcp/neuralcosmology-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/neuralcosmology-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/neuralcosmology-com/well-known/neuralcosmology-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/neuralcosmology-com-security.txt
- group: agent
  href: https://artifacts.apis.io/neuralcosmology-com/well-known/neuralcosmology-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neuralcosmology-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/neuralcosmology-com/hosts/neuralcosmology-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neuralcosmology-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/neuralcosmology-com/vendors/neuralcosmology-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neuralcosmology-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neuralcosmology
- group: auth
  href: https://artifacts.apis.io/neuralcosmology-com/security/neuralcosmology-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/neuralcosmology-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/neuralcosmology-com/security/neuralcosmology-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuralcosmology-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neuralcosmology.com/
- group: docs
  title: ''
  type: Documentation
  url: https://neuralcosmology.com/en/
- group: company
  title: ''
  type: About
  url: https://neuralcosmology.com/en/about
- group: other
  title: ''
  type: Books
  url: https://neuralcosmology.com/en/books
- group: other
  title: ''
  type: Science
  url: https://neuralcosmology.com/en/science
- group: other
  title: ''
  type: Essays
  url: https://neuralcosmology.com/en/essays
- group: other
  title: ''
  type: Lectures
  url: https://neuralcosmology.com/en/lectures
coverage:
  checked: '2026-11-19'
  detail: MCP endpoint requires POST JSON-RPC, which is disallowed by policy
  evidence:
  - status: 405
    url: https://neuralcosmology.com/mcp
  reason: auth-required
  state: gated
created: '2026-11-19'
description: Neural Cosmology is a research and publishing initiative that explores consciousness, cosmology, and information‑theoretic physics as a unified network. It offers an online library of books, essays, experiments, and lectures, providing free access to opening chapters and preprints, along with code and data for testing its hypotheses. The project aims to present a testable model of the universe as a learning network, integrating insights from neuroscience, cosmology, and quantum physics.
image: https://neuralcosmology.com/api/og?t=Neural+Cosmology+%E2%80%94+consciousness+and+the+universe+as+a+network&k=home&l=en&s=Mikhail+Savchenko%27s+Neural+Cosmology+programme%3A+books%2C+a+preprint%2C+essays+and+lectures+on+consciousness+and+the+universe+as+a+learning+network.
layout: provider
mcp_servers:
- description: Remote MCP server at neuralcosmology.com.
  name: Neural Cosmology MCP Server
  slug: neuralcosmology-com-mcp-yml
modified: '2026-11-19'
name: Neural Cosmology
nav: Providers
network: true
overview: 'Neural Cosmology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Consciousness, cosmology, Physics, Research, and Publishing.


  Neural Cosmology''s developer surface includes documentation and 15 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 9.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.62
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 61.7
    operational_transparency: 14.3
  previous_composite: 9.6
  provenance:
    mcp: first-party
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
security:
- kind: domain-security
  name: Neural Cosmology Domain Security
  slug: neuralcosmology-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Neural Cosmology Vulnerability Disclosure
  slug: neuralcosmology-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: neuralcosmology-com
tags:
- Consciousness
- cosmology
- Physics
- Research
- Publishing
website: https://neuralcosmology.com/
---
