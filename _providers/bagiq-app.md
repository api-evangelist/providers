---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: BagIQ offers a disc‑golf bag builder and analysis tool; its API is exposed via an MCP endpoint.
  name: BagIQ API
  slug: bagiq-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/bagiq-app/changelog/bagiq-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bagiq-app-changelog.yml
- group: auth
  href: https://artifacts.apis.io/bagiq-app/security/bagiq-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bagiq-app-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/bagiq-app/llms/bagiq-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bagiq-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/bagiq-app/mcp/bagiq-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bagiq-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/bagiq-app/well-known/bagiq-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bagiq-app-security.txt
- group: agent
  href: https://artifacts.apis.io/bagiq-app/well-known/bagiq-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bagiq-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/bagiq-app/hosts/bagiq-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bagiq-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/bagiq-app/vendors/bagiq-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bagiq-app-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://bagiq.app/release-notes
- group: auth
  href: https://artifacts.apis.io/bagiq-app/security/bagiq-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bagiq-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bagiq-app/security/bagiq-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bagiq-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bagiq.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bagiq.app/privacy.html
- group: company
  title: ''
  type: Blog
  url: https://bagiq.app/release-notes.html
- group: other
  href: https://artifacts.apis.io/bagiq-app/privacy/bagiq-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bagiq-app-privacy-policy.yml
coverage:
  checked: '2026-11-02'
  detail: The provider's public website and docs contain no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://bagiq.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: BagIQ is a free disc‑golf bag builder and gap‑analysis tool that helps players identify missing or overlapping disc slots in their bag. Using real flight data from DiscList™, the app analyses a user’s throws to suggest which discs would improve coverage, highlights redundant discs, and offers live retailer pricing. The service runs entirely in the browser with optional cloud sync via a short bag code, requires no account, and is available on desktop and mobile devices.
image: https://app.bagiq.app/assets/images/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at data.bagiq.app.
  name: BagIQ MCP Server
  slug: bagiq-app-mcp-yml
modified: '2026-11-02'
name: BagIQ
nav: Providers
network: true
overview: 'BagIQ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Disc Golf, Bag Builder, Sports, and Artificial Intelligence.


  BagIQ''s developer surface includes changelog, engineering blog, and 13 more developer resources.'
plans:
- name: BagIQ Plans Pricing
  plan_count: 0
  slug: bagiq-app-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: BagIQ Rate Limits
  slug: bagiq-app-rate-limits
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 12.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.74
  coverage:
    artifact_dirs: 23
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.7
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BagIQ Authentication
  slug: bagiq-app-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: BagIQ Domain Security
  slug: bagiq-app-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: BagIQ Vulnerability Disclosure
  slug: bagiq-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bagiq-app
tags:
- Disc Golf
- Bag Builder
- Sports
- Artificial Intelligence
website: https://bagiq.app/
---
