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
  - security
  - sandbox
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote streamable-HTTP MCP server, listed in the official MCP Registry as io.oraxlabs.adthread.publisher/adthread-preview, that previews labeled sponsored-card fixtures for AI app results. Its preview
  name: AdThread Sponsored Card Preview MCP
  slug: adthread-sponsored-card-preview-mcp
- description: Unauthenticated browser preview endpoint linked from the AdThread MCP preview guide that returns a fictional sandbox Sponsored card (label, merchant, title, description, disclosure, call to action) fo
  name: AdThread Sponsored Card Preview API
  slug: adthread-preview-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/oraxlabs-io/conventions/oraxlabs-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oraxlabs-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/oraxlabs-io/sandbox/oraxlabs-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/oraxlabs-io-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/oraxlabs-io/mcp/oraxlabs-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oraxlabs-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/oraxlabs-io/hosts/oraxlabs-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oraxlabs-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/oraxlabs-io/vendors/oraxlabs-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oraxlabs-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://oraxlabs.io/
- group: auth
  href: https://artifacts.apis.io/oraxlabs-io/security/oraxlabs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oraxlabs-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://adthread.oraxlabs.io/learn
- group: start
  title: ''
  type: GettingStarted
  url: https://adthread.oraxlabs.io/learn/sponsored-cards-mcp-preview
- group: operate
  title: ''
  type: Support
  url: https://oraxlabs.io/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oraxlabs.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oraxlabs.io/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://adthread.oraxlabs.io/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://oraxlabs.io/privacy/
- group: other
  title: ''
  type: AgeAssurance
  url: https://oraxlabs.io/support/
created: '2026-12-25'
description: OraXLabs, LLC operates ORA, an adult (18+) mobile app for original vertical short dramas with canon-synced fictional-character chat and image or video creation, and AdThread, a closed-beta service that places clearly labeled Sponsored cards (travel affiliate offers) beside AI results in publisher web apps. AdThread publishes a free, read-only remote MCP sandbox server (preview_sponsored_card) and a browser preview that return fictional sample cards with no account, API key, charges or tracked impressions; live placement requires pilot review.
image: https://oraxlabs.io/app/assets/hero-campaign-v1.webp
layout: provider
mcp_servers:
- description: Remote MCP server at publisher.adthread.oraxlabs.io over streamable HTTP; 1 tool listed.
  name: AdThread Sponsored Card Preview
  slug: adthread-preview
- description: ''
  name: MCP Registry entry
  slug: mcp-registry-entry
modified: '2026-12-25'
name: OraXLabs
nav: Providers
network: true
overview: 'OraXLabs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Sponsored Content, MCP, and AI Applications.


  OraXLabs'' developer surface includes sandbox, documentation, getting-started guide, support, and 11 more developer resources.'
plans:
- name: OraXLabs Plans Pricing
  plan_count: 0
  slug: oraxlabs-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: OraXLabs Rate Limits
  slug: oraxlabs-io-rate-limits
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 18.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.73
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 68.3
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OraXLabs Domain Security
  slug: oraxlabs-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: oraxlabs-io
tags:
- Company
- Advertising
- Sponsored Content
- MCP
- AI Applications
- Travel
- Entertainment
- Short Video
website: https://oraxlabs.io/
---
