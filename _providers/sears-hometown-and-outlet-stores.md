---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sears-hometown-and-outlet-stores-inc-
coverage:
  checked: '2026-08-28'
  detail: Sears Hometown and Outlet Stores was liquidated under Chapter 7 in February 2023 and its corporate domain shos.com is now a parked HostGator page — it presents a wildcard *.hostgator.com TLS certificate, redirects the root to /404.html, and answers HTTP 406 on every path — while developer.shos.com and api.shos.com no longer resolve at all.
  evidence:
  - note: TLS name mismatch (*.hostgator.com); with verification disabled the root redirects to https://www.shos.com/404.html — a parked-domain soft-404, not a company site.
    status: 200
    url: https://www.shos.com/
  - status: 406
    url: https://www.shos.com/.well-known/security.txt
  - status: 406
    url: https://www.shos.com/robots.txt
  - note: DNS does not resolve (NXDOMAIN).
    status: 0
    url: https://developer.shos.com/
  - note: DNS does not resolve (NXDOMAIN).
    status: 0
    url: https://api.shos.com/
  - note: NXDOMAIN — previously carried in this file as the company Website; a slug-shaped guess that has never resolved. Removed as a dead pointer.
    status: 0
    url: https://www.sears-hometown-and-outlet-stores.com/
  - note: Redirects to https://www.sears.com/ — the former Sears Outlet brand domain is now controlled by Transformco, a different company, so it is not recorded here as this provider's website.
    status: 200
    url: https://www.searsoutlet.com/
  - note: Verified live — the only surviving pointer for this company.
    status: 200
    url: https://www.linkedin.com/company/sears-hometown-and-outlet-stores-inc-
  reason: defunct
  state: none
created: '2026-03-24'
description: 'Sears Hometown and Outlet Stores, Inc. (NASDAQ: SHOS) was a national retailer of home appliances, lawn and garden equipment, tools and hardware, spun off from Sears Holdings in October 2012 and operating two segments: Sears Hometown and Hardware, a largely franchised network of smaller-format stores in rural and suburban markets, and Sears Outlet, which sold new, one-of-a-kind, out-of-carton, discontinued, obsolete, used, reconditioned, overstocked and scratch-and-dent merchandise. The company was acquired by Transform Holdco (Transformco) and ESL Investments in October 2019, at which point the Sears Outlet business was sold on to Franchise Group and rebranded American Freight. Sears Hometown filed for Chapter 11 in December 2022 and converted to a Chapter 7 liquidation in February 2023. The company is defunct: it never operated a public developer program, and its corporate domain shos.com is now a parked registrar page serving a wildcard *.hostgator.com certificate and a 404,
  so there is no API surface, documentation, or /.well-known/ document left to profile.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sears-hometown-and-outlet-stores.png
layout: provider
modified: '2026-09-15'
name: Sears Hometown and Outlet Stores
nav: Providers
network: true
overview: Sears Hometown and Outlet Stores is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Specialty Retail, Home Appliances, Tools and Hardware, and Lawn and Garden.
press:
- date: ''
  title: Advertising Paper.docx - In 1910 S. Duncan Black & Alonzo...
  url: https://www.coursehero.com/file/59959320/Advertising-Paperdocx/
- date: ''
  title: Sears looks to boost Kenmore and Craftsman brands with new hire
  url: https://www.reuters.com/article/business/sears-looks-to-boost-kenmore-and-craftsman-brands-with-new-hire-idUSKCN0QU054/
- date: ''
  title: Securities Enforcement and Litigation Update
  url: https://www.sullcrom.com/SullivanCromwell/_Assets/PDFs/Memos/Securities-Enforcement-Litigation-Update-2025.pdf
- date: ''
  title: Newly Proposed Amendments to the Delaware General ...
  url: https://www.stblaw.com/about-us/publications/view/2025/02/19/newly-proposed-amendments-to-the-delaware-general-corporation-law
- date: ''
  title: Stanley Black & Decker Completes Purchase Of Craftsman ...
  url: https://www.prnewswire.com/news-releases/stanley-black--decker-completes-purchase-of-craftsman-brand-from-sears-holdings-300420760.html
random_paper: 11
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: sears-hometown-and-outlet-stores
tags:
- Retail
- Specialty Retail
- Home Appliances
- Tools and Hardware
- Lawn and Garden
- Franchise Retail
- Defunct Company
- Defunct
---
