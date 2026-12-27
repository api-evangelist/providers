---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
    mcp_server: platform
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
  score: 2.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.simpleprints.com/blog
- group: company
  title: ''
  type: Website
  url: https://simpleprints.com
- group: company
  title: ''
  type: Website
  url: https://getsimpleprints.com
- group: agent
  href: https://artifacts.apis.io/storytree/llms/storytree-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/storytree-llms.txt
- group: agent
  href: https://artifacts.apis.io/storytree/mcp/storytree-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/storytree-mcp.yml
- group: agent
  href: https://artifacts.apis.io/storytree/well-known/storytree-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/storytree-well-known.yml
- group: auth
  href: https://artifacts.apis.io/storytree/security/storytree-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storytree-domain-security.yml
created: '2026-07-17'
description: 'Storytree Inc. is a Palo Alto consumer photo company, backed by 500 Global, that operates SimplePrints (simpleprints.com, formerly getsimpleprints.com) — a mobile-first service that turns the photos on your phone into physical products: layflat and mini photo books, canvas prints, metal prints and metal desk prints, photo cards, and wall calendars. The app pulls images directly from the phone with no exporting or reformatting, and the business adds a referral program, promotional discounts, and a schools program. SimplePrints is a business-to-consumer mobile app and does NOT publish a developer API, SDKs, OpenAPI, or a developer portal. The one machine-consumable surface it exposes is a Wix-hosted llms.txt and a generic Wix Site MCP endpoint for agentic access to public site content (business details, site search, and a bridge to Wix business-solution APIs).'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/storytree.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.simpleprints.com over HTTP; 7 tools listed.
  name: Storytree MCP Server
  slug: simpleprints-site
modified: '2026-10-06'
name: Storytree
nav: Providers
network: true
overview: 'Storytree is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photo Printing, Consumer, Mobile App, and Photography.


  Storytree''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.19
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 4.2
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/storytree/storytree-2026-09-02T160950.png
security:
- kind: domain-security
  name: Storytree Domain Security
  slug: storytree-domain-security
  summary_line: TLSv1.3 · DMARC
slug: storytree
tags:
- Company
- Photo Printing
- Consumer
- Mobile App
- Photography
- E-Commerce
- Wix
- MCP
website: https://simpleprints.com
---
