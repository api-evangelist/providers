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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Jainebooks digital library
  name: Jainebooks API
  slug: api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/jainebooks-org/llms/jainebooks-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jainebooks-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/jainebooks-org/mcp/jainebooks-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jainebooks-org-mcp.yml
- group: other
  href: https://artifacts.apis.io/jainebooks-org/hosts/jainebooks-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jainebooks-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/jainebooks-org/vendors/jainebooks-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jainebooks-org-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jainebooks.org/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://jainebooks.org/login
- group: auth
  href: https://artifacts.apis.io/jainebooks-org/security/jainebooks-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jainebooks-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jainebooks.org/
coverage:
  checked: '2026-11-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the documented API reference page.
  evidence:
  - status: 404
    url: https://jainebooks.org/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Jainebooks is a digital platform offering a vast collection of Jain literature, including books, magazines, audiobooks, articles, manuscripts, and more. It provides free access to over 11,000 books and thousands of other resources across various subjects such as philosophy, literature, and religious texts, supporting multiple languages and serving a global Jain community.
layout: provider
mcp_servers:
- description: Remote MCP server at jainebooks.org.
  name: Jainebooks MCP Server
  slug: jainebooks-org-mcp-yml
modified: '2026-11-12'
name: Jainebooks
nav: Providers
network: true
overview: Jainebooks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Jain, Books, Digital Library, Free Access, and Multilingual.
random_paper: 34
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 18.4
      score: 7.0
      weight: 0.15
    base: 10.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.44
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jainebooks-org/jainebooks-org-2026-12-08T221537.png
security:
- kind: domain-security
  name: Jainebooks Domain Security
  slug: jainebooks-org-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: jainebooks-org
tags:
- Jain
- Books
- Digital Library
- Free Access
- Multilingual
website: https://jainebooks.org/
---
