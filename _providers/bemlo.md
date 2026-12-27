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
- description: Bemlo provides scheduling and staffing APIs, but no machine‑readable specification was found.
  name: Bemlo API
  slug: bemlo-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.bemlo.com/security
- group: agent
  href: https://artifacts.apis.io/bemlo/llms/bemlo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bemlo-llms.txt
- group: other
  href: https://artifacts.apis.io/bemlo/hosts/bemlo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bemlo-hosts.yml
- group: other
  href: https://artifacts.apis.io/bemlo/vendors/bemlo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bemlo-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.bemlo.com/
- group: auth
  title: ''
  type: Security
  url: https://www.bemlo.com/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bemlo.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.bemlo.com/en/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.bemlo.com/blog
- group: auth
  href: https://artifacts.apis.io/bemlo/security/bemlo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bemlo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bemlo/security/bemlo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bemlo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bemlo.com/en
coverage:
  checked: '2026-12-10'
  detail: Developer documentation is only available via JavaScript‑rendered pages, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://www.bemlo.com/en
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: Bemlo provides AI‑driven scheduling and staffing solutions for health and social care organisations, including municipalities, regions and private care providers. Their platform replaces email, spreadsheets and manual processes with a unified system that automates shift planning, pool management and agency staffing while ensuring compliance with working‑time regulations and collective agreements. Bemlo’s solution integrates with payroll systems, offers real‑time visibility of staffing costs, and is ISO 27001 certified, supporting GDPR‑compliant data protection. The company serves dozens of Swedish municipalities and hospitals, helping them reduce staffing gaps and improve operational efficiency.
image: https://www.bemlo.com/og?title=Scheduling+and+staffing+for+health+and+social+care
layout: provider
modified: '2026-12-10'
name: Bemlo
nav: Providers
network: true
overview: 'Bemlo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Scheduling, Staffing, Healthcare, and Artificial Intelligence.


  Bemlo''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 12.1
      score: 12.3
      weight: 0.15
    base: 13.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 13.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bemlo Domain Security
  slug: bemlo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Bemlo Trust Center
  slug: bemlo-trust-center
  summary_line: ISO 27001, GDPR
slug: bemlo
tags:
- Company
- Scheduling
- Staffing
- Healthcare
- Artificial Intelligence
- Sweden
website: https://www.bemlo.com/en
---
