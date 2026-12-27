---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Save This One provides a bookmarking API documented at the developer portal.
  name: Save This One API
  slug: save-this-one-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/savethisone-com/plans/savethisone-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/savethisone-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/savethisone-com/changelog/savethisone-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/savethisone-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/savethisone-com/llms/savethisone-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/savethisone-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/savethisone-com/mcp/savethisone-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/savethisone-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/savethisone-com/well-known/savethisone-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/savethisone-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/savethisone-com/hosts/savethisone-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/savethisone-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/savethisone-com/vendors/savethisone-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/savethisone-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://savethisone.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://savethisone.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.savethisone.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://savethisone.com/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://savethisone.com/uses/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://savethisone.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://savethisone.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://savethisone.com/integrations/getting-started
- group: auth
  href: https://artifacts.apis.io/savethisone-com/security/savethisone-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/savethisone-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://savethisone.com/
coverage:
  checked: '2026-11-23'
  detail: Developer portal provides documentation but no OpenAPI or other machine-readable contract was found after probing common spec URLs.
  evidence:
  - status: 404
    url: https://savethisone.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Save This One is a web service that lets users bookmark and organize links they want to keep. It offers a simple interface to save URLs with one click, organize them into collections, and retrieve them quickly. The platform emphasizes ease of use, fast access, and a clean design, aiming to help users manage their favorite web resources efficiently.
image: https://savethisone.com/opengraph-image?87e6dc12fede232f
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.savethisone.com requiring OAuth.
  name: Save This One MCP Server
  slug: savethisone-com-mcp-yml
modified: '2026-11-23'
name: Save This One
nav: Providers
network: true
overview: 'Save This One is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bookmarking, Productivity, Software-as-a-Service, and Company.


  Save This One''s developer surface includes changelog, documentation, engineering blog, getting-started guide, and 13 more developer resources.'
plans:
- name: Save This One Plans Pricing
  plan_count: 1
  slug: savethisone-com-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 23.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.16
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 58.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.2
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Save This One Domain Security
  slug: savethisone-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: savethisone-com
tags:
- Bookmarking
- Productivity
- Software-as-a-Service
- Company
website: https://savethisone.com/
---
