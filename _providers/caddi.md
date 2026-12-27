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
  type: Website
  url: https://caddi.com
- group: company
  title: ''
  type: Blog
  url: https://caddi.com/news/
- group: operate
  title: ''
  type: Support
  url: https://caddi.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://caddi.com/drawer/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://caddi.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://caddi.com/information-security/
- group: auth
  title: ''
  type: TrustCenter
  url: https://us.caddi.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://us.caddi.com/security/
- group: auth
  href: https://artifacts.apis.io/caddi/security/caddi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caddi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/caddi/security/caddi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/caddi-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/caddi/llms/caddi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/caddi-llms.txt
- group: other
  href: https://artifacts.apis.io/caddi/privacy/caddi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/caddi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/caddi/compliance/caddi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/caddi-compliance.yml
created: '2026-07-17'
description: CADDi is a Tokyo-headquartered manufacturing-technology company that builds an AI Data Platform for industrial manufacturers. Its two products, CADDi Drawer and CADDi Quote, aggregate scattered 2D engineering drawings and supply-chain data into a single searchable asset, offering keyword and drawing-similarity search, automatic extraction of dimensions, text and shapes, and AI-assisted quotation and sourcing. The platform serves procurement, engineering, sales, production, quality, and leadership teams across automotive, robotics, and precision-machinery sectors, and connects to ERP, CAM, CAD, and quality systems via batch and CSV imports. CADDi was surfaced as a portfolio company of Atomico and DCM Ventures and added to the API Evangelist network. It does not currently publish a public developer API or SDK.
image: https://cdn.prod.website-files.com/669fe4d27f9a80ea7a7ec842/67a9971b039ada5db7b1125f_CADDi%20website%20thumbnail-AI%20data%20platform%20(1)-min.png
layout: provider
modified: '2026-07-18'
name: CADDi
nav: Providers
network: true
overview: 'CADDi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial, Manufacturing, Procurement, and Supply Chain.


  CADDi''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 14.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.12
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caddi/caddi-2026-07-25T204209.png
security:
- kind: domain-security
  name: CADDi Domain Security
  slug: caddi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: CADDi Trust Center
  slug: caddi-trust-center
  summary_line: SOC 2 Type II, ISO 27001, ITAR Registered, GDPR
slug: caddi
tags:
- Company
- Industrial
- Manufacturing
- Procurement
- Supply Chain
- Engineering Data
- Artificial Intelligence
website: https://caddi.com
---
