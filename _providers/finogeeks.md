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
    agent_skills: partial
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.9
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/finogeeks/llms/finogeeks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finogeeks-llms.txt
- group: other
  href: https://artifacts.apis.io/finogeeks/hosts/finogeeks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finogeeks-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://finogeeks.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/finogeeks
- group: company
  title: ''
  type: Blog
  url: https://www.finogeeks.com/blog
- group: auth
  href: https://artifacts.apis.io/finogeeks/security/finogeeks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finogeeks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finogeeks.com
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/finogeeks/finsafe
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/finogeeks/fintether
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/finogeeks/agent-safety-arena
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/finogeeks/cursor-armada
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/finogeeks/finhub-whitelabel
coverage:
  checked: '2026-12-01'
  detail: Finogeeks website provides no public API documentation or machine‑readable spec.
  evidence:
  - status: 200
    url: https://finogeeks.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Finogeeks, operating under the brand FinAIOS, provides a financial‑grade AI operating system and the FinClip super‑app platform for enterprises. Founded in 2017 in Shenzhen, the company offers a cloud‑native digital engine that connects knowledge bases, intelligent agents, and business systems, delivering secure governance and AI‑driven automation across banking, securities, insurance, manufacturing, and other sectors. With over 800 enterprise customers and a developer community exceeding 50,000, Finogeeks aims to be the core infrastructure for digital transformation in finance and beyond.
image: https://www.finogeeks.com/home-ai-os/hero-flow.png
layout: provider
modified: '2026-12-01'
name: Finogeeks
nav: Providers
network: true
overview: 'Finogeeks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Artificial Intelligence, Fintech, and Enterprise.


  Finogeeks'' developer surface includes engineering blog and 11 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 8.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.79
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.3
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Finogeeks Domain Security
  slug: finogeeks-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: finogeeks
tags:
- Company
- Technology
- Artificial Intelligence
- Fintech
- Enterprise
- Cloud
website: https://finogeeks.com
---
