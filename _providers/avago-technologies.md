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
- group: auth
  title: ''
  type: Security
  url: https://www.broadcom.com/products/mainframe/security
- group: other
  title: ''
  type: Leadership
  url: https://www.broadcom.com/products/cybersecurity/endpoint/management/it-management-suite
- group: other
  href: https://artifacts.apis.io/avago-technologies/hosts/avago-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avago-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/avago-technologies/vendors/avago-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/avago-technologies-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.broadcom.com/company/news
- group: auth
  href: https://artifacts.apis.io/avago-technologies/security/avago-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avago-technologies-domain-security.yml
- group: company
  title: Avago Technologies (redirects to Broadcom)
  type: Website
  url: https://www.avagotech.com/
- group: other
  title: Avago Technologies llms.txt
  type: ParentCompany
  url: https://apis.io/providers/broadcom/
coverage:
  checked: '2026-11-25'
  detail: 'Avago Technologies Limited renamed itself Broadcom Limited on 1 February 2016 after acquiring Broadcom Corporation, so the brand has no surface of its own: every path on avagotech.com returns an HTTP 301 to broadcom.com, avago.com is a third-party domain-brokerage landing page, and no Avago GitHub organization, developer portal, package or machine-readable contract exists.'
  evidence:
  - status: 301
    url: https://www.avagotech.com/
  - status: 301
    url: https://www.avagotech.com/openapi.json
  - status: 301
    url: https://www.avagotech.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/avagotech
  - status: 200
    url: https://avago.com/
  reason: defunct
  state: none
created: '2026-09-13'
description: 'Avago Technologies Limited was the Singapore-headquartered semiconductor company spun out of Agilent Technologies'' semiconductor products group in 2005 that acquired Broadcom Corporation for $37 billion on February 1, 2016 and renamed itself Broadcom Limited, today Broadcom Inc. (NASDAQ: AVGO). Avago is therefore not a subsidiary of Broadcom but its legal predecessor and former corporate name. The brand is retired: every path on avagotech.com returns an HTTP 301 to broadcom.com, avago.com is a third-party domain-brokerage landing page rather than a company site, and no Avago-branded developer portal, documentation, OpenAPI, SDK, package or GitHub organization exists. API surfaces once associated with Avago product lines (LSI and Emulex storage controllers, fiber optics, RF) are published today by Broadcom and are profiled under the broadcom record.'
image: https://www.broadcom.com/media/blt4ac44e0e6c6d8341/bltc5b68e1455ec0786/6954499867fae30d2f04a43e/brcm_preview_image@72ppi.jpg
layout: provider
modified: '2026-11-25'
name: Avago Technologies
nav: Providers
network: true
overview: 'Avago Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Hardware, Electronic Components, and Acquired.


  Avago Technologies'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 7.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.48
  coverage:
    artifact_dirs: 12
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
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avago-technologies/avago-technologies-2026-10-11T101027.png
security:
- kind: domain-security
  name: Avago Technologies Domain Security
  slug: avago-technologies-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: avago-technologies
tags:
- Company
- Semiconductors
- Hardware
- Electronic Components
- Acquired
- Legacy Brand
- Broadcom
website: https://www.avagotech.com/
---
