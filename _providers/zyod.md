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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/zyod/hosts/zyod-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zyod-hosts.yml
- group: other
  href: https://artifacts.apis.io/zyod/vendors/zyod-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zyod-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zyod/security/zyod-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zyod-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zyod.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zyod.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://zyod.com/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: zyod.com is a Webflow marketing site for an apparel manufacturer whose only machine surfaces are a customer login portal (app.zyod.com) and a default nginx page on api.zyod.com; no developer docs, llms.txt, OpenAPI, GraphQL, MCP or agent card exist on any of its hosts.
  evidence:
  - status: 200
    url: https://zyod.com/
  - status: 200
    url: https://api.zyod.com/
  - status: 404
    url: https://zyod.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: ZYOD (Zyod Commerce Private Limited, Gurugram, India) is a design-to-delivery apparel manufacturing company for fashion brands, offering AI-assisted design, 3D sampling, garment manufacturing and delivery with a customer platform for order tracking and transparency. Backed by Lightspeed Venture Partners and RTP Global. It publishes no public developer program, API documentation or machine-readable API contract.
image: https://cdn.prod.website-files.com/65c9a7c623ab16435fce4b7e/65f3f137e23c9d1366a4ceff_OG_WHATSAPP.jpg
layout: provider
modified: '2026-12-24'
name: ZYOD
nav: Providers
network: true
overview: ZYOD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Apparel, Fashion, Manufacturing, and Supply Chain.
random_paper: 14
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.7
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ZYOD Domain Security
  slug: zyod-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zyod
tags:
- Company
- Apparel
- Fashion
- Manufacturing
- Supply Chain
- India
website: https://zyod.com/
---
