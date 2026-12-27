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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/liminary-io/hosts/liminary-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/liminary-io-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://liminary.io/security
- group: start
  title: ''
  type: GettingStarted
  url: https://liminary.io/docs/connect-claude-to-liminary-mcp-server-setup
- group: company
  title: ''
  type: Website
  url: https://liminary.io/
- group: auth
  href: https://artifacts.apis.io/liminary-io/security/liminary-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/liminary-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/liminary-io/security/liminary-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liminary-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://liminary.io/docs
- group: company
  title: ''
  type: Blog
  url: https://liminary.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://liminary.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liminary.io/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://liminary.io/updates
coverage:
  checked: '2026-12-25'
  detail: Liminary's own goodbye page says Adobe acquired its technology and the service was sunset on December 16, 2026, and the documented MCP host api.liminary.io/api/mcp/ no longer resolves in DNS.
  evidence:
  - status: 200
    url: https://liminary.io/goodbye
  - status: 0
    url: https://api.liminary.io/api/mcp/
  - status: 200
    url: https://liminary.io/docs/connect-claude-to-liminary-mcp-server-setup
  reason: defunct
  state: none
created: '2026-12-25'
description: 'Liminary was an AI knowledge companion and memory layer for professionals and small teams: it captured research from the web, documents and meetings (via its Magnet meeting assistant), recalled and fact-checked it with source citations, and exposed the library to AI assistants through a remote MCP server (documented at https://api.liminary.io/api/mcp/, OAuth scopes mcp:read, mcp:write and mcp:full). Adobe acquired Liminary''s technology and its team joined Adobe; the service was sunset on December 16, 2026, new sign-ups were closed and customer data was scheduled for deletion. The API host no longer resolves.'
image: https://framerusercontent.com/assets/Zuy5h9IzbjbP8MPOzRbBuvOF4cs.png
layout: provider
modified: '2026-12-25'
name: Liminary
nav: Providers
network: true
overview: 'Liminary is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Knowledge Management, Research, and MCP.


  Liminary''s developer surface includes getting-started guide, documentation, engineering blog, pricing, changelog, and 6 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Liminary Domain Security
  slug: liminary-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Liminary Vulnerability Disclosure
  slug: liminary-io-vulnerability-disclosure
  summary_line: no policy recorded
slug: liminary-io
tags:
- Company
- Artificial Intelligence
- Knowledge Management
- Research
- MCP
- Acquired
- Defunct
website: https://liminary.io/
---
