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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/jopp-ai/llms/jopp-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jopp-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/jopp-ai/hosts/jopp-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jopp-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/jopp-ai/vendors/jopp-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jopp-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://jopp.ai/auth/sign-in
- group: other
  title: ''
  type: Leadership
  url: https://jopp.ai/lohn/management
- group: auth
  href: https://artifacts.apis.io/jopp-ai/security/jopp-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jopp-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jopp.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://jopp.ai/ueber-jopp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jopp.ai/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jopp.ai/nutzungsbedingungen
- group: operate
  title: ''
  type: Contact
  url: https://jopp.ai/kontakt
coverage:
  checked: '2026-11-13'
  detail: The documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://jopp.ai/ueber-jopp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-13'
description: jopp is a Swiss job search and application platform that helps users create profiles, upload resumes, and automatically generate tailored applications for open positions across Switzerland. The service aggregates listings from various employers, provides salary estimates, and streamlines the application process, aiming to simplify job hunting for candidates and improve hiring efficiency for companies.
layout: provider
modified: '2026-11-13'
name: jopp
nav: Providers
network: true
overview: 'jopp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Job Search, Switzerland, Recruiting, Artificial Intelligence, and Automation.


  jopp''s developer surface includes documentation and 10 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 12.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: jopp Domain Security
  slug: jopp-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jopp-ai
tags:
- Job Search
- Switzerland
- Recruiting
- Artificial Intelligence
- Automation
website: https://jopp.ai/
---
