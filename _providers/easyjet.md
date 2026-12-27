---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:Partner Gated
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
api_count: 1
apis:
- description: easyJet's hosted client-side widget platform for partner and white-label sites. Each widget is a script tag on brand.easyjet.com whose behaviour is driven by query-string parameters and scoped to a pa
  name: easyJet Brand Widget Service (easyDom)
  slug: brand-widgets
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/easyjet/hosts/easyjet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/easyjet-hosts.yml
- group: build
  href: https://artifacts.apis.io/easyjet/integrations/easyjet-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/easyjet-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/easyjet/vendors/easyjet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/easyjet-vendors.yml
- group: auth
  href: https://artifacts.apis.io/easyjet/security/easyjet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easyjet-domain-security.yml
- group: design
  href: https://artifacts.apis.io/easyjet/conformance/easyjet-conformance.yml
  title: Standards posture, including the verified negative NDC finding
  type: Conformance
  url: conformance/easyjet-conformance.yml
- group: agent
  href: https://artifacts.apis.io/easyjet/llms/easyjet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/easyjet-llms.txt
- group: other
  href: https://artifacts.apis.io/easyjet/well-known/easyjet-well-known.yml
  title: /.well-known/ probe record (zero documents found)
  type: DiscoveryProbe
  url: well-known/easyjet-well-known.yml
- group: operate
  title: easyJet Help Centre
  type: Support
  url: https://www.easyjet.com/en/help
- group: start
  title: Create a myeasyJet account
  type: SignUp
  url: https://www.easyjet.com/en/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.easyjet.com/en/policy/privacy
- group: company
  title: ''
  type: Website
  url: https://www.easyjet.com/
- group: other
  title: easyJet distribution charter (version March 2026)
  type: DistributionCharter
  url: https://www.easyjet.com/en/business/distribution-charter
- group: other
  title: easyJet approved aggregator and GDS channels
  type: ApprovedChannels
  url: https://www.easyjet.com/en/business/approved-channels-
- group: start
  title: Travel trade partners hub
  type: PartnerPortal
  url: https://www.easyjet.com/en/business/travel-trade-partners
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://www.easyjet.com/en/policy/acceptable-use
- group: commercial
  title: ''
  type: PrivacyNotice
  url: https://www.easyjet.com/en/policy/privacy
- group: commercial
  title: easyJet privacy notice (PDF, DL8050 V3)
  type: PrivacyNotice
  url: https://www.easyjet.com/ejcms/cache/medialibrary/Files/Privacy-notice/DL8050-Web-privacy-policy-2023-V3.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.easyjet.com/en/terms-and-conditions
- group: other
  title: easyJet business fares
  type: BusinessFares
  url: https://www.easyjet.com/en/business/business-fares
- group: operate
  title: Charter flights and series seat allotments
  type: Contact
  url: mailto:charters@easyjet.com
- group: operate
  title: easyJet data protection team
  type: Contact
  url: mailto:data.protection@easyJet.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/easyjet
- group: company
  title: ''
  type: Careers
  url: https://careers.easyjet.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://corporate.easyjet.com/
- group: commercial
  href: https://artifacts.apis.io/easyjet/terms/easyjet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/easyjet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/easyjet/eligibility/easyjet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/easyjet-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/easyjet/data-license/easyjet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/easyjet-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: API hosts api.easyjet.com and brand.easyjet.com return HTTP 403 Access Denied, indicating partner‑gated access.
  evidence:
  - status: 403
    url: https://api.easyjet.com/graphql
  reason: auth-required
  state: gated
created: '2026-07-28'
description: 'easyJet Airline Company Limited is a British low-cost short-haul carrier registered in England (company number 03034606, registered office Hangar 89, London Luton Airport, Luton, Bedfordshire, LU2 9PF), flying a point-to-point network that its own trade pages describe as connecting more than 155 airports across 35 countries. Its home market is the United Kingdom and its commercial centre of gravity is intra-European leisure and short-haul business traffic, extended by the easyJet holidays package business and by ancillary products (seat selection, hold and large cabin bags, Flex, Pass Extra, Smart+, Inclusive and Inclusive Plus fare bundles). easyJet sits at the direct end of the airline distribution chain. It was built without a GDS dependency and still sells the overwhelming majority of its seats through its own website and app; agency and OTA access exists but is a controlled secondary channel rather than the primary rail. That channel is governed by a published Distribution
  Charter (version March 2026) which permits a Reseller to access easyJet Data in exactly two ways — "via an easyJet Approved Channel which has entered into an API agreement with easyJet" or "directly via the easyJet API, if the Reseller has a Direct API Agreement with easyJet" — and which explicitly forbids screen scraping and any other automated extraction. easyJet publishes the list of Approved Channels and a per-partner functionality matrix current to the end of May 2026: Amadeus, Anaxys, Bewotec, Duffel, JFA Systems, Kyte, Paxport, Peakwork, Sabre, Travelfusion, Travelport, Traveltek, Viaxoft and Ypsilon. Its API posture, stated honestly, is commercial-agreement-gated and undocumented. There is no developer portal — developer, developers, docs, apis, ndc, partner, partners, trade, agent, sandbox, dev, portal, connect and xml subdomains of easyjet.com all fail to resolve — and no machine-readable contract of any kind is published: no OpenAPI, no Swagger, no AsyncAPI, no GraphQL schema,
  no security.txt, no llms.txt and no .well-known API catalogue. Two real API hostnames do exist, api.easyjet.com and b2b.easyjet.com, but both sit behind Akamai and return HTTP 403 Access Denied on every path probed. Just as importantly, easyJet is not an NDC carrier: the March 2026 charter never mentions NDC, easyJet does not appear on ndctracker.com''s list of 73 airlines with launched or in-development NDC programmes, and its aggregators describe the connection as a direct-connect API rather than an NDC one — Duffel labels it "Direct Connect". A reseller therefore integrates against a bilateral, proprietary, unpublished interface under an English-law contract that easyJet may amend without notice and under which it reserves the right to restrict, suspend or terminate access and to cancel bookings already made. A second enrichment pass on 2026-07-28 did find one live, anonymously reachable easyJet integration surface the first pass missed: the easyWidget / easyDom partner component platform
  at brand.easyjet.com, a hosted JavaScript widget service that partner and white-label sites embed for easyJet page chrome and for easyJet customer sign-in, registration and visitor recognition. It is undocumented, partner-scoped by a query-string partner identifier and built on legacy jQuery, but it is real and it is the only easyJet interface that answers a stranger with a 200. The REST hostnames stay closed, and this record stays honest about the difference: only what can be verified is catalogued, and an Akamai-gated hostname is still not listed as an API.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-28'
name: easyJet
nav: Providers
network: true
overview: 'easyJet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, United Kingdom, Aviation, Airlines, and Low Cost Carrier.


  easyJet''s developer surface includes support, signup flow, and 25 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 14.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.67
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 14.7
  provenance:
    conformance: first-party
    mcp: unknown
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
screenshot: https://apis.io/screenshots/easyjet/easyjet-2026-10-11T185554.png
security:
- kind: domain-security
  name: easyJet Domain Security
  slug: easyjet-domain-security
  summary_line: TLSv1.3 · DMARC
slug: easyjet
tags:
- Travel
- United Kingdom
- Aviation
- Airlines
- Low Cost Carrier
- Europe
- Distribution
- Booking
- Ancillaries
website: https://www.easyjet.com/
---
