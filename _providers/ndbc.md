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
api_count: 5
apis:
- description: Provides access to the last 45 days of meteorological and oceanographic observations from NDBC moored buoys and C-MAN coastal stations. Data files are served via HTTPS at https://www.ndbc.noaa.gov/dat
  name: NDBC Real-Time Data Service
  slug: realtime-data-service
- description: Delivers a consolidated snapshot of the most recent observation from every active NDBC and partner station, refreshed every five minutes. The flat text file at https://www.ndbc.noaa.gov/data/latest_ob
  name: NDBC Latest Observations Service
  slug: latest-observations-service
- description: Provides quality-controlled historical observations from NDBC stations organized as annual files (prior years) and monthly files (current year) accessible at https://www.ndbc.noaa.gov/data/historical/
  name: NDBC Historical Archive Service
  slug: historical-archive-service
- description: Exposes NDBC station time-series data as NetCDF files through a THREDDS Data Server (TDS) at https://dods.ndbc.noaa.gov/ using the OPeNDAP protocol. Dataset categories include standard meteorology (st
  name: NDBC THREDDS/OPeNDAP NetCDF Service
  slug: thredds-netcdf-service
- description: Provides near-real-time ocean surface current speeds and directions derived from High-Frequency (HF) radar systems operated by NDBC and partner networks in various nearshore areas of the United States
  name: NDBC HF Radar Surface Currents Service
  slug: hf-radar-service
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.noaa.gov/
- group: auth
  href: https://artifacts.apis.io/ndbc/security/ndbc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ndbc-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.ndbc.noaa.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ndbc.noaa.gov/docs/ndbc_web_data_guide.pdf
- group: docs
  title: ''
  type: Documentation
  url: https://www.ndbc.noaa.gov/faq/rt_data_access.shtml
- group: docs
  title: ''
  type: Documentation
  url: https://www.ndbc.noaa.gov/faq/measdes.shtml
- group: docs
  title: ''
  type: Documentation
  url: https://www.ndbc.noaa.gov/faq/stations.shtml
- group: operate
  title: ''
  type: Contact
  url: https://www.ndbc.noaa.gov/contacts.shtml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.noaa.gov/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.noaa.gov/disclaimer
created: '2026-06-13'
description: The NOAA National Data Buoy Center (NDBC) operates a global network of over 1,000 moored buoys, drifting buoys, Coastal-Marine Automated Network (C-MAN) stations, and partner stations that continuously measure and transmit meteorological and oceanographic conditions. Real-time and historical data — wind direction and speed, wave height and period, sea surface temperature, atmospheric pressure, air temperature, dew point, visibility, and salinity — are distributed freely via HTTP file URLs, a THREDDS/OPeNDAP server (NetCDF), an RSS observation feed, and a latest-observations snapshot updated every five minutes. No API key or authentication is required; data is in the public domain under U.S. government open-data policy.
image: https://www.ndbc.noaa.gov/images/nws/nws_logo.png
layout: provider
modified: '2026-06-13'
name: NDBC — National Data Buoy Center
nav: Providers
network: true
overview: 'NDBC — National Data Buoy Center is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include NOAA, Marine, Buoys, Ocean, and Weather.


  NDBC — National Data Buoy Center''s developer surface includes developer portal, documentation, and 8 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 13.3
      score: 7.0
      weight: 0.15
    base: 12.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.62
  coverage:
    artifact_dirs: 8
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 71.4
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ndbc/ndbc-2026-06-20T190220.png
security:
- kind: domain-security
  name: NDBC — National Data Buoy Center Domain Security
  slug: ndbc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ndbc
tags:
- NOAA
- Marine
- Buoys
- Ocean
- Weather
- Waves
- Meteorological
- Oceanographic
- Real-Time
- Historical
- Government
- Open Data
website: https://www.noaa.gov/
---
