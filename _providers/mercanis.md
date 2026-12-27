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
  href: https://artifacts.apis.io/mercanis/security/mercanis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mercanis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mercanis.com/
- group: company
  title: ''
  type: Blog
  url: https://www.mercanis.com/blog-overview
- group: operate
  title: ''
  type: Support
  url: https://www.mercanis.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mercanis.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mercanis.com/terms-and-conditions-for-customers
- group: other
  href: https://artifacts.apis.io/mercanis/privacy/mercanis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mercanis-privacy-policy.yml
created: '2026-07-17'
description: Mercanis is an AI-powered procurement platform that automates the end-to-end source-to-contract lifecycle for enterprise procurement teams. It combines structured intake, connected sourcing (RFx and supplier comparison), supplier relationship management, contract lifecycle management, and risk, compliance and spend analytics, coordinated by a large fleet of autonomous AI agents. Mercanis serves sectors including energy and utilities, pharma and chemicals, automotive, consumer goods, manufacturing, and construction, and integrates with ERP systems such as SAP and NetSuite alongside procurement networks like Unite. The company is headquartered in Germany with SOC-certified, GDPR-compliant infrastructure. No public developer API, documentation, or /.well-known discovery surface has been identified as of this enrichment pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mercanis.png
layout: provider
modified: '2026-07-20'
name: Mercanis
nav: Providers
network: true
overview: 'Mercanis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Applicative Saas, Procurement, Sourcing, and Supplier Management.


  Mercanis'' developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.57
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mercanis/mercanis-2026-08-07T172546.png
security:
- kind: domain-security
  name: Mercanis Domain Security
  slug: mercanis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mercanis
tags:
- Company
- Applicative Saas
- Procurement
- Sourcing
- Supplier Management
- Contract Management
- Spend Analytics
- Source-to-Contract
- AI Agents
website: https://www.mercanis.com/
---
