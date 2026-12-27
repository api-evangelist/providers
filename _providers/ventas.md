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
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/ventas/rules/ventas-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ventas-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ventas/json-ld/ventas-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ventas-context.jsonld
- group: design
  href: https://artifacts.apis.io/ventas/vocabulary/ventas-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ventas-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/ventas/hosts/ventas-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ventas-hosts.yml
- group: build
  href: https://artifacts.apis.io/ventas/integrations/ventas-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ventas-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ventas/vendors/ventas-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ventas-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ventasreit.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ventasreit.com/privacy-security
- group: auth
  href: https://artifacts.apis.io/ventas/security/ventas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ventas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ventasreit.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.ventasreit.com/overview/default.aspx
- group: other
  title: ''
  type: AnnualReport
  url: https://ir.ventasreit.com/financials/annual-reports/default.aspx
- group: operate
  title: ''
  type: PressReleases
  url: https://ir.ventasreit.com/press-releases/
- group: other
  title: ''
  type: SECFilings
  url: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000740260&type=10-K&dateb=&owner=include&count=40
- group: operate
  title: ''
  type: Contact
  url: https://www.ventasreit.com/contact
- group: company
  title: ''
  type: About
  url: https://www.ventasreit.com/about-ventas
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.ventasreit.com/
  reason: no-developer-program
  state: none
created: '2026-03-24'
description: Ventas, Inc. is a leading S&P 500 healthcare real estate investment trust (REIT) that owns and operates a diversified portfolio of senior housing communities, medical office buildings, life‑science research facilities, and health‑system properties across the United States, Canada, and the United Kingdom. Leveraging its proprietary Ventas OI data platform, the company provides operational intelligence to manage approximately 1,400 assets, driving growth through strategic capital raising, investment, and asset management. Ventas serves investors via public financial data providers and SEC EDGAR filings, and does not expose a public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ventas.png
json_schemas:
- name: Ventas Healthcare Property
  property_count: 11
  slug: ventas-property
json_structures:
- name: Ventas Property Structure
  property_count: 0
  slug: ventas-property-structure
jsonld:
- class_count: 31
  name: Ventas Context
  property_count: 2
  slug: ventas-context
layout: provider
modified: '2026-05-03'
name: Ventas
nav: Providers
network: true
overview: 'Ventas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Real Estate, REIT, Senior Housing, and Life Sciences.


  The Ventas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
press:
- date: ''
  title: How Ventas is using AI for real estate & net zero
  url: https://www.mckinsey.com/industries/real-estate/our-insights/how-ventas-used-machine-learning-and-ai-to-create-a-net-zero-plan
- date: ''
  title: Financials - Quarterly Results - Ventas IR
  url: https://ir.ventasreit.com/financials/quarterly-results/default.aspx
- date: ''
  title: Performance Marketing Agency, Beeby Clark+Meyler ...
  url: https://www.prnewswire.com/news-releases/performance-marketing-agency-beeby-clarkmeyler-pushes-the-boundaries-of-ai-led-advertising-with-the-release-of-ventas-ai-an-ai-stack-delivering-more-measurable-and-rapid-creative-testing-and-optimization-302179293.html
- date: ''
  title: Creative Testing at Scale - Ventas AI
  url: https://www.beebyclarkmeyler.com/ventas-ai
- date: ''
  title: Ventas Reports Fourth Quarter and Full Year 2025 Results ...
  url: https://ir.ventasreit.com/news/news-details/2026/Ventas-Reports-Fourth-Quarter-and-Full-Year-2025-Results-Provides-2026-Outlook-and-Increases-Dividend/default.aspx
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ventas — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ventas-jsonschema-spectral-rules
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 14.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.44
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 23.5
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 14.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ventas/ventas-2026-06-20T200911.png
security:
- kind: domain-security
  name: Ventas Domain Security
  slug: ventas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ventas
tags:
- Healthcare
- Real Estate
- REIT
- Senior Housing
- Life Sciences
- Fortune 500
website: https://www.ventasreit.com/
---
