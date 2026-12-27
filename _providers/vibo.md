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
- group: agent
  href: https://artifacts.apis.io/vibo/llms/vibo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vibo-llms.txt
- group: auth
  href: https://artifacts.apis.io/vibo/well-known/vibo-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vibo-help-security.txt
- group: agent
  href: https://artifacts.apis.io/vibo/well-known/vibo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vibo-well-known.yml
- group: other
  href: https://artifacts.apis.io/vibo/hosts/vibo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vibo-hosts.yml
- group: other
  href: https://artifacts.apis.io/vibo/vendors/vibo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vibo-vendors.yml
- group: build
  href: https://artifacts.apis.io/vibo/packages/vibo-packages.yml
  title: ''
  type: SDKs
  url: packages/vibo-packages.yml
- group: build
  href: https://artifacts.apis.io/vibo/packages/vibo-packages.yml
  title: ''
  type: Packages
  url: packages/vibo-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.vibodj.com/en/articles/11665970-getting-started-with-vibo-scanner
- group: auth
  href: https://artifacts.apis.io/vibo/security/vibo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vibodj.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://web.vibodj.com/privacy-and-legal/privacy-notice-website
- group: commercial
  title: ''
  type: TermsOfService
  url: https://web.vibodj.com/privacy-and-legal/privacy-notice-website
- group: docs
  title: ''
  type: Documentation
  url: https://help.vibodj.com/en/
- group: operate
  title: ''
  type: Support
  url: https://help.vibodj.com/en/
coverage:
  checked: '2026-11-16'
  detail: Documentation is provided as HTML pages without any publicly accessible OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://help.vibodj.com/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Vibo is a DJ planning platform founded over a decade ago, offering a mobile‑first app that helps wedding and event DJs manage playlists, timelines, client details, and event logistics. Built by a team of audio engineers and developers, Vibo integrates with major music platforms and DJ software, providing customizable templates, client communication tools, and secure data handling. The service is operated by Vibe Beat Audience Experience Ltd., an Israeli company (Company No. 515094803).
layout: provider
modified: '2026-11-16'
name: Vibo
nav: Providers
network: true
overview: 'Vibo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include DJ, Event Planning, Music, Software-as-a-Service, and Israel.


  Vibo''s developer surface includes getting-started guide, documentation, support, and 11 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.42
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.4
  provenance:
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
  name: Vibo Domain Security
  slug: vibo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vibo
tags:
- DJ
- Event Planning
- Music
- Software-as-a-Service
- Israel
website: https://vibodj.com/
---
