---
access_model:
  confidence: high
  label: Paid · OnTheMarket agent membership and a data-feed agreement required
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - terms-of-use
  - documentation
  - probes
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
api_count: 1
apis:
- description: OnTheMarket's member-only feed API for estate-agency CRM software. It is modelled on the Rightmove Real Time Datafeed (RTDF/ADF) specification, with OnTheMarket-specific differences in request and res
  name: OnTheMarket Real Time Datafeed (RTDF) API
  slug: onthemarket-real-time-datafeed-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/onthemarket/security/onthemarket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onthemarket-domain-security.yml
- group: design
  href: https://artifacts.apis.io/onthemarket/conformance/onthemarket-conformance.yml
  title: Standards conformance assessment (derived)
  type: Conformance
  url: conformance/onthemarket-conformance.yml
- group: design
  href: https://artifacts.apis.io/onthemarket/lifecycle/onthemarket-lifecycle.yml
  title: Versioning, deprecation, SLA and status posture
  type: Lifecycle
  url: lifecycle/onthemarket-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/onthemarket/packages/onthemarket-packages.yml
  title: Client-library survey (no first-party packages)
  type: Packages
  url: packages/onthemarket-packages.yml
- group: agent
  href: https://artifacts.apis.io/onthemarket/llms/onthemarket-llms.txt
  title: API Evangelist-generated llms.txt for OnTheMarket
  type: LLMsTxt
  url: llms/onthemarket-llms.txt
- group: agent
  title: OnTheMarket Expert llms.txt (published by OnTheMarket, saved verbatim)
  type: LLMsTxt
  url: https://expert.onthemarket.com/llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.onthemarket.com/
- group: company
  title: ''
  type: About
  url: https://www.onthemarket.com/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onthemarket.com/terms/
- group: commercial
  title: Privacy notice (redirects to the CoStar Group global privacy notice)
  type: PrivacyPolicy
  url: https://www.onthemarket.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.onthemarket.com/content/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.onthemarket.com/content/feed/
- group: operate
  title: OnTheMarket Expert Help Centre (member-facing)
  type: HelpCenter
  url: https://expert.onthemarket.com/help-centre/
- group: company
  title: ''
  type: Partners
  url: https://expert.onthemarket.com/our-partners/
- group: operate
  title: ''
  type: Support
  url: https://expert.onthemarket.com/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://expert.onthemarket.com/join-us/
- group: start
  title: ''
  type: Login
  url: https://expert.onthemarket.com/apps/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OnTheMarket
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/onthemarket/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.costargroup.com/
- group: commercial
  href: https://artifacts.apis.io/onthemarket/terms/onthemarket-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onthemarket-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onthemarket/eligibility/onthemarket-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onthemarket-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/onthemarket/ai-preferences/onthemarket-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/onthemarket-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/onthemarket/data-license/onthemarket-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onthemarket-data-license.yml
created: '2026-07-26'
description: 'OnTheMarket is the third-largest residential property portal in the United Kingdom, operating onthemarket.com. It was founded in 2013 by Agents'' Mutual Limited as an agent-owned challenger to Rightmove and Zoopla, listed on AIM as OnTheMarket plc, and was acquired outright by CoStar Group in December 2023 for approximately GBP 99 million. In a market with no MLS and no cooperative listing standard, OnTheMarket sits at the demand end of the value chain: consumers search the portal, and listings arrive from member estate agents'' CRM systems rather than from a shared data pool. Its API posture is honest and narrow. There is no public developer portal — developer., developers., api. and docs.onthemarket.com do not resolve, and /developers, /api, /docs, /openapi.json, /swagger.json and /api-docs all return 404 on the main site. What does exist is a member-only integration surface: the OnTheMarket Real Time Datafeed (RTDF), a Rightmove-RTDF-compatible feed API served from the live,
  OnTheMarket-operated host realtime-api.onthemarket.com, used by agency CRM vendors to push listings and pull branch enquiries on behalf of member agents. No machine-readable contract for it is published anywhere; OnTheMarket''s developer guide is distributed under agreement, and every path on the host returns 404 to an anonymous caller. There is no RESO Web API or Data Dictionary certification, no OData $metadata document and no Universal Property Identifier anywhere in the stack — RESO is a North American construct and the UK has never adopted it, so "certified but unreachable" does not apply here; there is no certification layer in this market at all. OnTheMarket publishes no open data. The genuinely open UK property layer belongs to the public sector — HM Land Registry Price Paid Data and Ordnance Survey — and none of it comes from the portals. OnTheMarket''s own Terms of Use go further than most and expressly forbid automated access to any page other than the home page.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/onthemarket.png
layout: provider
modified: '2026-07-26'
name: OnTheMarket
nav: Providers
network: true
overview: 'OnTheMarket is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, United Kingdom, Property Listings, Property Portal, and PropTech.


  OnTheMarket''s developer surface includes engineering blog, support, signup flow, and 21 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 17.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.88
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 16.9
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/onthemarket/onthemarket-2026-08-07T190422.png
security:
- kind: domain-security
  name: OnTheMarket Domain Security
  slug: onthemarket-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onthemarket
tags:
- Real Estate
- United Kingdom
- Property Listings
- Property Portal
- PropTech
- Rentals
- Estate Agents
- Data Feed
- New Homes
- Commercial Real Estate
website: https://www.onthemarket.com/
---
