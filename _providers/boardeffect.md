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
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.boardeffect.com/blog/
- group: auth
  href: https://artifacts.apis.io/boardeffect/security/boardeffect-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/boardeffect-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/boardeffect/security/boardeffect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boardeffect-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/boardeffect
- group: company
  title: ''
  type: Website
  url: https://www.boardeffect.com
- group: company
  title: ''
  type: Website
  url: https://www.diligent.com/products/boardeffect
- group: docs
  title: ''
  type: Documentation
  url: https://help.diligentoneplatform.com/helpdocs/d1p/en-us/Content/boardeffect/board_management_with_boardeffect.htm
- group: docs
  title: ''
  type: Documentation
  url: https://developer.diligent.com/
- group: commercial
  title: ''
  type: Plans
  url: https://www.boardeffect.com/pricing/
- group: other
  href: https://artifacts.apis.io/boardeffect/compliance/boardeffect-compliance.yml
  title: ''
  type: Attestations
  url: compliance/boardeffect-compliance.yml
created: '2026-07-05'
description: BoardEffect is a board management (board portal) platform for meetings, agendas, board books, document libraries, committees, workrooms, surveys, and voting, purpose-built for mission-driven organizations such as nonprofits, healthcare systems, higher education institutions, foundations, and credit unions. BoardEffect is owned by Diligent and is delivered as part of the Diligent One Platform. It does not publish a self-serve public developer API - integrations are handled through a customer-facing Integration Panel (SSO plus documented web services) provisioned per tenant, and the separate Diligent Developer Portal (developer.diligent.com) exposes APIs for the Diligent One GRC platform rather than for BoardEffect's board-management data. Pricing is contact-sales only (annual subscription, tiered by users).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/boardeffect.png
layout: provider
modified: '2026-10-06'
name: BoardEffect
nav: Providers
network: true
overview: 'BoardEffect is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Board Management, Governance, Meetings, Non-Profit, and Diligent.


  BoardEffect''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.36
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boardeffect/boardeffect-2026-07-25T203519.png
security:
- kind: domain-security
  name: BoardEffect Domain Security
  slug: boardeffect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: BoardEffect Trust Center
  slug: boardeffect-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
slug: boardeffect
tags:
- Board Management
- Governance
- Meetings
- Non-Profit
- Diligent
website: https://www.boardeffect.com
---
