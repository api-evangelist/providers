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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gdacs-org/mcp/gdacs-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gdacs-org-mcp.yml
- group: other
  href: https://artifacts.apis.io/gdacs-org/hosts/gdacs-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gdacs-org-hosts.yml
- group: auth
  href: https://artifacts.apis.io/gdacs-org/security/gdacs-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gdacs-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gdacs.org/
- group: docs
  title: ''
  type: Documentation
  url: https://gdacs.org/Knowledge/overview.aspx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gdacs.org/About/termofuse.aspx
- group: operate
  title: ''
  type: Contact
  url: https://gdacs.org/About/contactus.aspx
coverage:
  checked: '2026-11-09'
  detail: The provider's site returns HTML pages for typical OpenAPI URLs (e.g., /openapi.json) instead of a machine‑readable spec.
  evidence:
  - status: 200
    url: https://gdacs.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: GDACS (Global Disaster Awareness and Coordination System) is a cooperation framework between the United Nations, the European Commission and disaster managers worldwide. It provides real‑time alerts, maps, satellite imagery and detailed event reports for sudden‑onset disasters such as earthquakes, floods, cyclones and wildfires, helping authorities and humanitarian organisations coordinate response and share information.
layout: provider
mcp_servers:
- description: Remote MCP server at api.gdacs.org.
  name: Global Disaster Awareness and Coordination System MCP Server
  slug: gdacs-org-mcp-yml
modified: '2026-11-09'
name: Global Disaster Awareness and Coordination System
nav: Providers
network: true
overview: 'Global Disaster Awareness and Coordination System is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Disaster, Alerts, Maps, Coordination, and UN.


  Global Disaster Awareness and Coordination System''s developer surface includes documentation and 6 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.01
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.3
    operational_transparency: 0.0
  previous_composite: 7.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gdacs-org/gdacs-org-2026-12-08T211502.png
security:
- kind: domain-security
  name: Global Disaster Awareness and Coordination System Domain Security
  slug: gdacs-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: gdacs-org
tags:
- Disaster
- Alerts
- Maps
- Coordination
- UN
website: https://gdacs.org/
---
