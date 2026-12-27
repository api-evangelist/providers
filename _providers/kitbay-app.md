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
api_count: 1
apis:
- description: Kitbay provides a curated directory of MCP servers and agent skills for AI assistants, with documentation at https://kitbay.app/guides/.
  name: Kitbay MCP Directory
  slug: kitbay-mcp-directory
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/kitbay-app/llms/kitbay-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kitbay-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/kitbay-app/well-known/kitbay-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kitbay-app-security.txt
- group: agent
  href: https://artifacts.apis.io/kitbay-app/well-known/kitbay-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kitbay-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/kitbay-app/hosts/kitbay-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kitbay-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/kitbay-app/vendors/kitbay-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kitbay-app-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://kitbay.app/areas/security/
- group: auth
  href: https://artifacts.apis.io/kitbay-app/security/kitbay-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kitbay-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kitbay-app/security/kitbay-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kitbay-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kitbay.app/
- group: docs
  title: ''
  type: Documentation
  url: https://kitbay.app/agents/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kitbay.app/privacy/
- group: other
  title: ''
  type: Disclaimer
  url: https://kitbay.app/disclaimer/
- group: docs
  title: ''
  type: Documentation
  url: https://kitbay.app/agents/
coverage:
  checked: '2026-11-22'
  detail: The documentation pages are JavaScript‑rendered single‑page apps, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://kitbay.app/guides/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Kitbay is a curated directory of MCP servers and agent skills for AI assistants, covering a wide range of software tools such as Figma, Godot, and Zotero. It lists publicly available MCP servers and skill definitions, enabling AI agents to discover, verify, and integrate tool-specific capabilities without requiring authentication. The platform is maintained by the Kitbay editorial team and provides documentation, methodology, and contact information for contributors and users.
layout: provider
modified: '2026-11-22'
name: Kitbay
nav: Providers
network: true
overview: 'Kitbay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, MCP, Directory, and Tools.


  Kitbay''s developer surface includes documentation and 12 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 9.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.26
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 71.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kitbay Domain Security
  slug: kitbay-app-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Kitbay Vulnerability Disclosure
  slug: kitbay-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kitbay-app
tags:
- Company
- Artificial Intelligence
- MCP
- Directory
- Tools
website: https://kitbay.app/
---
