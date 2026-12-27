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
  href: https://artifacts.apis.io/brace/security/brace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brace.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brace-ai
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/brace_stock/
- group: operate
  title: Fintech Powerhouses, Stavvy and Brace, Join Forces to Lead Servicing Innovation
  type: PressRelease
  url: https://press.stavvy.com/stavvy-acquires-brace
- group: design
  href: https://artifacts.apis.io/brace/lifecycle/brace-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brace-lifecycle.yml
coverage:
  checked: '2026-08-08'
  detail: Brace was acquired by Stavvy (announced 1 August 2023) and fully absorbed — brace.ai now 301-redirects every path, including /robots.txt, to stavvy.com/mortgage-servicing-solution, and docs., developer., api. and app.brace.ai have all been removed from DNS, so there is no Brace-branded surface left to read.
  evidence:
  - status: 301
    url: https://brace.ai/
  - status: 404
    url: https://brace.ai/openapi.json
  - status: 404
    url: https://brace.ai/llms.txt
  - status: 0
    url: https://docs.brace.ai/
  - status: 0
    url: https://api.brace.ai/
  - status: 200
    url: https://press.stavvy.com/stavvy-acquires-brace
  reason: defunct
  state: none
created: '2026-08-08'
description: 'Brace (Brace Software, Inc., brace.ai) was a Culver City, California fintech founded in 2017 by Eric Rachmel and Amr Mohamed that rebuilt mortgage default servicing as software. Its Default Management Platform covered the end-to-end loss-mitigation lifecycle for servicers, lenders and investors — a homeowner engagement portal, a centralized responsive application, a rules and underwriting engine, document classification and data extraction, and event-driven communications and reporting — replacing the paper-based, inconsistent default workflows used by top U.S. mortgage servicers. The company raised a reported ~$30M and was acquired by Boston-based mortgage technology firm Stavvy, announced 1 August 2023, folding Brace''s loss-mitigation platform into Stavvy''s eClosing, digital notarization and foreclosure suite. Brace does not survive as an independent surface: brace.ai now 301-redirects every path to stavvy.com/mortgage-servicing-solution, and no docs., developer., api.
  or app. subdomain resolves in DNS. No public API, developer portal, machine-readable specification or SDK was ever published under the Brace brand — the Wayback CDX index for brace.ai carries no developer or API path — so this profile records identity and exit rather than an API surface.'
layout: provider
modified: '2026-09-16'
name: Brace
nav: Providers
network: true
overview: Brace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mortgage, Mortgage Servicing, Loss Mitigation, and Default Servicing.
random_paper: 29
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brace/brace-2026-09-02T144940.png
security:
- kind: domain-security
  name: Brace Domain Security
  slug: brace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brace
tags:
- Company
- Mortgage
- Mortgage Servicing
- Loss Mitigation
- Default Servicing
- Financial Services
- Fintech
- Real Estate
- Workflow Automation
- Acquired
- Defunct
website: https://brace.ai/
---
