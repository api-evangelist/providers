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
    auth_clarity: false
    cli: na
    consent_identity: deployed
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
  score: 6.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/veritaset-com/changelog/veritaset-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/veritaset-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/veritaset-com/security/veritaset-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/veritaset-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/veritaset-com/llms/veritaset-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veritaset-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/veritaset-com/mcp/veritaset-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/veritaset-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/veritaset-com/well-known/veritaset-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/veritaset-com-security.txt
- group: agent
  href: https://artifacts.apis.io/veritaset-com/well-known/veritaset-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veritaset-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/veritaset-com/hosts/veritaset-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/veritaset-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/veritaset-com/vendors/veritaset-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/veritaset-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://veritaset.com/changelog/
- group: auth
  href: https://artifacts.apis.io/veritaset-com/security/veritaset-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/veritaset-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/veritaset-com/security/veritaset-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veritaset-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veritaset.com/
- group: docs
  title: ''
  type: Documentation
  url: https://veritaset.com/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://veritaset.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://veritaset.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://veritaset.com/support/
- group: start
  title: ''
  type: GettingStarted
  url: https://veritaset.com/connect/
coverage:
  checked: '2026-11-28'
  detail: The provider website is a JavaScript‑rendered single‑page app with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://veritaset.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Veritaset provides unbiased, correct, and unfiltered mobile plan price data across 34 countries, serving as a ground truth layer for AI assistants. By publishing operator‑sourced pricing directly, it ensures that AI‑driven recommendations are based on factual, transparent information, free from commercial influence.
image: https://veritaset.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at veritaset.com.
  name: Veritaset MCP Server
  slug: veritaset-com-mcp-yml
modified: '2026-11-27'
name: Veritaset
nav: Providers
network: true
overview: 'Veritaset is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Veritaset''s developer surface includes changelog, documentation, support, getting-started guide, and 13 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 17.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.29
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 60.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Veritaset Domain Security
  slug: veritaset-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Veritaset Vulnerability Disclosure
  slug: veritaset-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: veritaset-com
tags:
- Company
website: https://veritaset.com/
---
