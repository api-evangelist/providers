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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/infotrack-com/plans/infotrack-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infotrack-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.infotrack.com/
- group: agent
  href: https://artifacts.apis.io/infotrack-com/llms/infotrack-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infotrack-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/infotrack-com/well-known/infotrack-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/infotrack-com-support-security.txt
- group: agent
  href: https://artifacts.apis.io/infotrack-com/well-known/infotrack-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infotrack-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/infotrack-com/hosts/infotrack-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infotrack-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/infotrack-com/vendors/infotrack-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infotrack-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.infotrack.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.infotrack.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infotrack.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.infotrack.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://search.infotrack.com/CourtFiling/Home/Login
- group: company
  title: ''
  type: Blog
  url: https://www.infotrack.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://support.infotrack.com/en/collections/19652504-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.infotrack.com/
- group: auth
  href: https://artifacts.apis.io/infotrack-com/security/infotrack-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/infotrack-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/infotrack-com/security/infotrack-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infotrack-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infotrack.com/
coverage:
  checked: '2026-11-12'
  detail: Provider docs are public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found after exhaustive probing.
  evidence:
  - status: 404
    url: https://api.infotrack.com/openapi.json
  - status: 404
    url: https://api.infotrack.com/openapi.yaml
  - status: 404
    url: https://api.infotrack.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: InfoTrack provides a cloud platform that lets legal professionals file court documents, order process serving, obtain electronic signatures, track docket activity, and deliver courtesy copies. The service integrates with practice‑management systems such as Clio, LEAP and NetDocuments, allowing users to upload documents, have fields auto‑filled, and manage the entire litigation workflow in one place.
image: https://www.infotrack.com/hubfs/Navattic%20product%20tour-1.png
layout: provider
modified: '2026-11-12'
name: InfoTrack
nav: Providers
network: true
overview: 'InfoTrack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Court-Filing, Process Serving, E-Signature, and Docket Sync.


  InfoTrack''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 13 more developer resources.'
plans:
- name: InfoTrack Plans Pricing
  plan_count: 6
  slug: infotrack-com-plans-pricing
random_paper: 5
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 27.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.9
  coverage:
    artifact_dirs: 12
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infotrack-com/infotrack-com-2026-12-08T220528.png
security:
- kind: domain-security
  name: InfoTrack Domain Security
  slug: infotrack-com-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: trust-center
  name: InfoTrack Trust Center
  slug: infotrack-com-trust-center
  summary_line: SOC 2
slug: infotrack-com
tags:
- Court-Filing
- Process Serving
- E-Signature
- Docket Sync
website: https://infotrack.com/
---
