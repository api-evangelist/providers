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
  href: https://artifacts.apis.io/zions-bancorporation/well-known/zions-bancorporation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zions-bancorporation-well-known.yml
- group: other
  href: https://artifacts.apis.io/zions-bancorporation/hosts/zions-bancorporation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zions-bancorporation-hosts.yml
- group: build
  href: https://artifacts.apis.io/zions-bancorporation/integrations/zions-bancorporation-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zions-bancorporation-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zions-bancorporation/vendors/zions-bancorporation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zions-bancorporation-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://zionsbancorporation.com/about-us/leadership/default.aspx
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.zionsbancorporation.com/
- group: auth
  href: https://artifacts.apis.io/zions-bancorporation/security/zions-bancorporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zions-bancorporation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zionsbancorporation.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zionsbank.com/business/treasury/treasury-internet-banking/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zions-bancorporation
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zionsbank.com/content/dam/zbna/disclosures/shared/general/privacynotice.pdf
coverage:
  checked: '2026-12-12'
  detail: Main website returns HTML only, no machine-readable API spec found.
  evidence:
  - status: 200
    url: https://www.zionsbank.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-23'
description: 'Zions Bancorporation, National Association is a nationally chartered bank and bank holding company headquartered in Salt Lake City, Utah, with roughly $87 billion in total assets. It is a super-regional operating a single national bank charter across seven regional divisional brands - Zions Bank, Amegy Bank, California Bank & Trust, National Bank of Arizona, Nevada State Bank, Vectra Bank Colorado, and The Commerce Bank of Washington - serving consumers, small business, and commercial/treasury clients across the Western United States. On the open-finance front Zions runs NO public first-party developer API portal: developer.zionsbank.com and api.zionsbank.com do not resolve, and its business digital-banking surface (Treasury Internet Banking at treasurygateway.zionsbank.com) is credential-gated with no published API reference or downloadable OpenAPI. As a large depository institution it is subject to the CFPB Section 1033 Personal Financial Data Rights rule, but Zions has not
  published a first-party data-access API or a documented FDX-conformant endpoint; consumer-permissioned data sharing in practice reaches Zions through third-party aggregators (Plaid/MX/Finicity/Akoya) rather than a first-party API surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Zions Bancorporation
nav: Providers
network: true
overview: 'Zions Bancorporation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Super-Regional Bank, and Treasury Management.


  Zions Bancorporation''s developer surface includes documentation and 10 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 20.4
      score: 10.2
      weight: 0.15
    base: 10.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.89
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zions-bancorporation/zions-bancorporation-2026-10-11T194311.png
security:
- kind: domain-security
  name: Zions Bancorporation Domain Security
  slug: zions-bancorporation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zions-bancorporation
tags:
- Financial Services
- Banking
- United States
- Super-Regional Bank
- Treasury Management
- Open Finance
website: https://www.zionsbancorporation.com/
---
