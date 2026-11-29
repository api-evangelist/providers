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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Markboard MCP server provides a Model Context Protocol allowing AI assistants to read and update boards via a streamable HTTP endpoint.
  name: Markboard MCP
  slug: markboard-mcp
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/markboard-work/security/markboard-work-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/markboard-work-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/markboard-work/well-known/markboard-work-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/markboard-work-well-known.yml
- group: other
  href: https://artifacts.apis.io/markboard-work/hosts/markboard-work-hosts.yml
  title: ''
  type: Hosts
  url: hosts/markboard-work-hosts.yml
- group: auth
  href: https://artifacts.apis.io/markboard-work/security/markboard-work-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/markboard-work-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/markboard-work/security/markboard-work-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/markboard-work-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://markboard.work/
- group: docs
  title: ''
  type: Documentation
  url: https://markboard.work/docs/mcp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://markboard.work/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://markboard.work/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://markboard.work/signup
- group: start
  title: ''
  type: Demo
  url: https://markboard.work/demo
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://markboard.work/api/mcp
  - status: 200
    url: https://markboard.work/
  reason: partner-login
  state: gated
created: '2026-11-17'
description: Markboard is a self‑hosted, markdown‑native Kanban board that lets teams organise work with cards written in real Markdown. It supports live‑synced collaboration, AI assistant integration via MCP, and a free demo board that runs entirely in the browser without storing any data. Users can sign up with email or social accounts, create workspaces, boards, cards, checklists, labels, comments and file attachments. The platform emphasizes privacy, giving users control over their data and offering API keys for programmatic access. The service is operated by an individual on a best‑effort basis, with no uptime guarantee, and is open to contributions.
image: https://markboard.work/opengraph-image.png?opengraph-image.06pi--qbd1m3f.png
layout: provider
modified: '2026-11-17'
name: Markboard
nav: Providers
network: true
overview: 'Markboard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Kanban, Markdown, Artificial Intelligence, and Self-Hosted.


  Markboard''s developer surface includes documentation, getting-started guide, and 9 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 15.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.8
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 21.4
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Markboard Domain Security
  slug: markboard-work-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Markboard Vulnerability Disclosure
  slug: markboard-work-vulnerability-disclosure
  summary_line: no policy recorded
slug: markboard-work
tags:
- Company
- Kanban
- Markdown
- Artificial Intelligence
- Self-Hosted
website: https://markboard.work/
---
