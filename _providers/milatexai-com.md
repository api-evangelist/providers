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
    agent_skills: false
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
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: MiLatexAI provides an MCP connector enabling AI models to read, edit, and improve LaTeX documents via Overleaf or Git repositories.
  name: MiLatexAI API
  slug: milatexai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/milatexai-com/llms/milatexai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/milatexai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/milatexai-com/hosts/milatexai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/milatexai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/milatexai-com/vendors/milatexai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/milatexai-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.milatexai.com/
- group: auth
  href: https://artifacts.apis.io/milatexai-com/security/milatexai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/milatexai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://milatexai.com/
coverage:
  checked: '2026-11-18'
  detail: Home page requires Cloudflare JavaScript challenge, preventing automated fetching of documentation.
  evidence:
  - status: 200
    url: https://milatexai.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: MiLatexAI provides an MCP connector that enables AI models like Claude and ChatGPT to read, edit, and improve LaTeX documents directly from Overleaf or Git repositories. Users can connect their Overleaf projects or GitHub, GitLab, and Bitbucket repositories, allowing the AI to make real commits, fix compile errors, manage citations, and generate figures, all while keeping tokens encrypted and secure. The service offers a free tier with unlimited reads and a paid Pro plan for guaranteed access and higher write limits.
image: https://milatexai.com/og.svg
layout: provider
modified: '2026-11-18'
name: MiLatexAI
nav: Providers
network: true
overview: MiLatexAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, LaTeX, Productivity, MCP, and Overleaf.
random_paper: 6
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 8.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.02
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.0
  provenance:
    mcp: derived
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
  name: MiLatexAI Domain Security
  slug: milatexai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: milatexai-com
tags:
- Artificial Intelligence
- LaTeX
- Productivity
- MCP
- Overleaf
- Version Control
website: https://milatexai.com/
---
