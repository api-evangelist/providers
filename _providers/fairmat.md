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
api_count: 1
apis:
- description: Fairmat provides reg‑tech APIs for document generation and compliance automation, but no public machine‑readable contract was found.
  name: Fairmat API
  slug: fairmat-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/fairmat/well-known/fairmat-customer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fairmat-customer-security.txt
- group: agent
  href: https://artifacts.apis.io/fairmat/well-known/fairmat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fairmat-well-known.yml
- group: other
  href: https://artifacts.apis.io/fairmat/hosts/fairmat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fairmat-hosts.yml
- group: build
  href: https://artifacts.apis.io/fairmat/packages/fairmat-packages.yml
  title: ''
  type: SDKs
  url: packages/fairmat-packages.yml
- group: build
  href: https://artifacts.apis.io/fairmat/packages/fairmat-packages.yml
  title: ''
  type: Packages
  url: packages/fairmat-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fairmat
- group: auth
  href: https://artifacts.apis.io/fairmat/security/fairmat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fairmat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fairmat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fairmat.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fairmat.com/en/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.fairmat.com/en/cookie-policy/
coverage:
  checked: '2026-12-01'
  detail: Docs site https://docs.fairmat.com/ returns a JavaScript shell with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://docs.fairmat.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Fairmat is a reg‑tech company based in Italy that provides software solutions for regulatory document generation, risk management and compliance automation. Since 2008 its platform supports the creation of Key Information Documents (KIDs) for PRIIPs, document management for insurance‑linked products, and a suite of tools for financial institutions to meet EU regulatory requirements. Fairmat’s products are used by banks, asset managers and insurers across Europe to streamline reporting, ensure data quality and reduce time‑to‑market for complex financial products.
image: https://www.fairmat.com/wp-content/uploads/2020/09/fairmat-soluzioni.jpg
layout: provider
modified: '2026-12-01'
name: Fairmat
nav: Providers
network: true
overview: 'Fairmat is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include RegTech, Financial Services, Compliance, Document Generation, and Italy.


  Fairmat''s developer surface includes documentation and 10 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 67.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 11.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fairmat Domain Security
  slug: fairmat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fairmat
tags:
- RegTech
- Financial Services
- Compliance
- Document Generation
- Italy
website: https://www.fairmat.com/
---
