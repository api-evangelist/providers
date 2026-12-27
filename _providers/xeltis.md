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
  href: https://artifacts.apis.io/xeltis/hosts/xeltis-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xeltis-hosts.yml
- group: auth
  href: https://artifacts.apis.io/xeltis/security/xeltis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xeltis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xeltis.com/
- group: company
  title: ''
  type: Blog
  url: https://xeltis.com/news-media/
- group: other
  title: ''
  type: RSSFeed
  url: https://xeltis.com/feed/
- group: operate
  title: ''
  type: Contact
  url: https://xeltis.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xeltis.com/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://xeltis.com/cookies-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xeltis/
coverage:
  checked: '2026-12-25'
  detail: Xeltis is a vascular-implant medtech whose WordPress site xeltis.com links no developer portal, API docs or contract; contract probes on xeltis.com and api.xeltis.com found no OpenAPI, AsyncAPI, GraphQL, MCP or WSDL, and the only JSON surface is the stock WordPress /wp-json/ CMS endpoint, not a company API.
  evidence:
  - status: 200
    url: https://xeltis.com/
  - status: 200
    url: https://xeltis.com/wp-json/
  - status: 404
    url: https://xeltis.com/asyncapi.yaml
  reason: no-developer-program
  state: none
created: '2026-12-25'
description: Xeltis is an international medtech company with roots in the Netherlands and commercial and clinical operations across Europe and the US. It develops restorative vascular implants (artificial vessels and valves) built on its proprietary Restorex polymer technology, based on supramolecular chemistry, which are gradually replaced by the patient's own living tissue. Its lead product, aXess, is a vascular access graft for hemodialysis patients. No public developer API is published on its website.
image: https://xeltis.com/wp-content/uploads/2023/07/Xeltis_Logo_Dark.png
layout: provider
modified: '2026-12-25'
name: Xeltis
nav: Providers
network: true
overview: 'Xeltis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Medical Technology, Vascular Implants, and Hemodialysis.


  Xeltis'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xeltis Domain Security
  slug: xeltis-domain-security
  summary_line: TLSv1.3 · DMARC
slug: xeltis
tags:
- Company
- Medical Devices
- Medical Technology
- Vascular Implants
- Hemodialysis
- Healthcare
- Regenerative Medicine
website: https://xeltis.com/
---
