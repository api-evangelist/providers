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
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
  score: 23.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Model Memory Connector (MCP) API for connecting AI clients to Penny, providing access to stored notes, preferences, and projects.
  name: MCP
  slug: mcp
artifact_total: 5
common:
- group: build
  href: https://artifacts.apis.io/mypenny-ai/cli/mypenny-ai-cli.yml
  title: ''
  type: CLI
  url: cli/mypenny-ai-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://mypenny.ai/privacy
- group: auth
  href: https://artifacts.apis.io/mypenny-ai/security/mypenny-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mypenny-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/mypenny-ai/llms/mypenny-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mypenny-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/mypenny-ai/mcp/mypenny-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mypenny-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mypenny-ai/well-known/mypenny-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mypenny-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mypenny-ai/hosts/mypenny-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mypenny-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mypenny-ai/vendors/mypenny-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mypenny-ai-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://mypenny.ai/docs/mcp
- group: auth
  href: https://artifacts.apis.io/mypenny-ai/security/mypenny-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mypenny-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mypenny-ai/security/mypenny-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mypenny-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mypenny-ai/security/mypenny-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mypenny-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mypenny.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://app.mypenny.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://mypenny.ai/get-started
- group: operate
  title: ''
  type: Support
  url: https://mypenny.ai/help
- group: company
  title: ''
  type: Blog
  url: https://mypenny.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mypenny.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mypenny.ai/privacy
coverage:
  checked: '2026-11-19'
  detail: The provider's documentation at https://mypenny.ai/docs/mcp is public but does not publish any machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://mypenny.ai/docs/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Helper Labs builds Penny, a portable AI memory platform that lets users own and control their personal data across AI tools. The service offers secure, encrypted storage of notes, preferences, and projects, enabling seamless portability between models like ChatGPT, Claude, and others. Founded by brothers Aaron and Peter, the company emphasizes user sovereignty over AI-generated memory, providing transparency, privacy, and a public tamper‑evident log of data access.
image: https://mypenny.ai/og/home.png
layout: provider
mcp_servers:
- description: 'Secure, portable AI memory: save and recall notes, profile context, trackers, tasks, and projects across AI tools.'
  name: Penny
  slug: penny
modified: '2026-11-18'
name: Helper Labs
nav: Providers
network: true
overview: 'Helper Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Memory, Data Portability, Encryption, MCP, and Cross‑AI Integration.


  Helper Labs'' developer surface includes CLI, documentation, API reference, getting-started guide, support, engineering blog, and 13 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 22.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.67
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Helper Labs Domain Security
  slug: mypenny-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Helper Labs Vulnerability Disclosure
  slug: mypenny-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Helper Labs Trust Center
  slug: mypenny-ai-trust-center
  summary_line: HIPAA, GDPR
slug: mypenny-ai
tags:
- AI Memory
- Data Portability
- Encryption
- MCP
- Cross‑AI Integration
- User Identity
website: https://mypenny.ai/
---
