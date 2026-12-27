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
  url: https://www.csx.com/index.cfm/customers/news/
- group: auth
  href: https://artifacts.apis.io/csx/security/csx-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/csx-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/csx/security/csx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/csx-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/csx-transportation
- group: company
  title: ''
  type: Website
  url: https://www.csx.com
- group: start
  title: ShipCSX Customer Portal
  type: Portal
  url: https://shipcsx.com
- group: other
  title: CSX Customers
  type: Customers
  url: https://www.csx.com/index.cfm/customers/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.csx.com/
- group: company
  title: ''
  type: About
  url: https://www.csx.com/index.cfm/about-us/company-overview/
created: '2026-03-21'
description: CSX Corporation is a Class I freight railroad operating one of the largest rail networks in the eastern United States, serving 23 states with roughly 20,000 route miles of track. CSX moves bulk commodities, intermodal shipments, and merchandise for industrial customers and operates the ShipCSX customer portal for shipment management, EDI integration, and freight tracking.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/csx.png
layout: provider
modified: '2026-10-06'
name: CSX
nav: Providers
network: true
overview: 'CSX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Class I Railroad, Freight, Intermodal, Logistics, and Rail.


  CSX''s developer surface includes engineering blog, developer portal, and 7 more developer resources.'
press:
- date: ''
  title: CSX embraces AI in drive to improve operations
  url: https://www.facebook.com/TrainsMagazine/posts/csx-embraces-ai-in-drive-to-improve-operations/1451690377002573/
- date: ''
  title: CSX CEO Touts AI Efficiency, U.S.-Led Growth and Service ...
  url: https://finance.yahoo.com/news/csx-ceo-touts-ai-efficiency-030715155.html
- date: ''
  title: 'CSX''s AI Strategy: Analysis of Dominance in Rail ...'
  url: https://www.klover.ai/csx-ai-strategy-analysis-of-dominance-in-rail-transportation-ai/
- date: ''
  title: CSX Modernizes Data Platform with Infosys & Microsoft
  url: https://www.prnewswire.com/news-releases/csx-modernizes-data-platform-with-infosys--microsoft-302695751.html
- date: ''
  title: CSX Introduces ChatBot to Streamline Real Estate Inquiries
  url: https://www.csx.com/index.cfm/customers/csx-introduces-chatbot-to-streamline-real-estate-inquiries/
random_paper: 14
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 8.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.94
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/csx/csx-2026-06-20T175327.png
security:
- kind: domain-security
  name: CSX Domain Security
  slug: csx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CSX Vulnerability Disclosure
  slug: csx-vulnerability-disclosure
  summary_line: no policy recorded
slug: csx
tags:
- Class I Railroad
- Freight
- Intermodal
- Logistics
- Rail
- Transportation
- Fortune 500
website: https://www.csx.com
---
