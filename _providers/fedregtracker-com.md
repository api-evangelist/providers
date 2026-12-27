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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API provides access to monitoring data for U.S. Federal Register alerts.
  name: FedReg Tracker API
  slug: fedreg-tracker-api
artifact_total: 5
common:
- group: auth
  title: ''
  type: Compliance
  url: https://fedregtracker.com/security
- group: auth
  href: https://artifacts.apis.io/fedregtracker-com/security/fedregtracker-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fedregtracker-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/fedregtracker-com/mcp/fedregtracker-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fedregtracker-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/fedregtracker-com/hosts/fedregtracker-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fedregtracker-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fedregtracker-com/vendors/fedregtracker-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fedregtracker-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fedregtracker-com/security/fedregtracker-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fedregtracker-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fedregtracker-com/security/fedregtracker-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fedregtracker-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fedregtracker-com/security/fedregtracker-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fedregtracker-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fedregtracker.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://fedregtracker.com/#how
- group: commercial
  title: ''
  type: Pricing
  url: https://fedregtracker.com/#pricing
- group: operate
  title: ''
  type: Support
  url: https://fedregtracker.com/#faq
- group: company
  title: ''
  type: Blog
  url: https://fedregtracker.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fedregtracker.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fedregtracker.com/privacy
coverage:
  checked: '2026-11-07'
  detail: The provider's site offers no machine‑readable API specification despite having an MCP endpoint.
  evidence:
  - status: 200
    url: https://fedregtracker.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: FedReg Tracker monitors the U.S. Federal Register and Public Inspection, alerting AI assistants and users about proposed rules, final rules, comment deadlines, and regulatory changes. The service provides real‑time alerts, official links, and a free tier with no credit‑card required, helping organizations stay compliant and informed.
layout: provider
mcp_servers:
- description: Remote MCP server at fedregtracker.com.
  name: FedReg Tracker MCP Server
  slug: fedregtracker-com-mcp-yml
modified: '2026-11-07'
name: FedReg Tracker
nav: Providers
network: true
overview: 'FedReg Tracker is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Federal, Regulations, Alerts, and Monitoring.


  FedReg Tracker''s developer surface includes getting-started guide, pricing, support, engineering blog, and 11 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.81
      facet: regulatory
      mean: 13.3
      score: 25.4
      weight: 0.15
    base: 14.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.78
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 10.5
    discoverability: 48.3
    operational_transparency: 9.5
  previous_composite: 16.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FedReg Tracker Domain Security
  slug: fedregtracker-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: FedReg Tracker Vulnerability Disclosure
  slug: fedregtracker-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: FedReg Tracker Trust Center
  slug: fedregtracker-com-trust-center
  summary_line: trust center published
slug: fedregtracker-com
tags:
- Federal
- Regulations
- Alerts
- Monitoring
website: https://fedregtracker.com/
---
