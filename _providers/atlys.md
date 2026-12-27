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
  band: agent-aware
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 13.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/atlys/security/atlys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlys-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.atlys.com/en-US
- group: other
  title: ''
  type: Enterprise
  url: https://enterprise.atlys.com/
- group: company
  title: ''
  type: Blog
  url: https://www.atlys.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.atlys.com/en-US/apply
- group: operate
  title: ''
  type: StatusPage
  url: https://www.atlys.com/transparency/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.atlys.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atlys.com/privacy
- group: company
  title: ''
  type: Careers
  url: https://careers.atlys.com/
- group: other
  title: ''
  type: iOS
  url: https://apps.apple.com/us/app/atlys-visas-on-time/id1514036839
- group: other
  title: ''
  type: Android
  url: https://play.google.com/store/apps/details?id=com.atlys.android
- group: agent
  href: https://artifacts.apis.io/atlys/llms/atlys-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atlys-llms.txt
- group: design
  href: https://artifacts.apis.io/atlys/lifecycle/atlys-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/atlys-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/atlys/terms/atlys-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atlys-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atlys/privacy/atlys-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atlys-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atlys/eligibility/atlys-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atlys-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atlys/ai-preferences/atlys-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atlys-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/atlys/data-license/atlys-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atlys-data-license.yml
created: '2026-07-17'
description: Atlys is a digital visa application platform that helps travelers obtain tourist, business, and transit visas on time for 150+ destinations, backed by a guarantee. Founded in 2020 by Mohak Nahta and headquartered in San Francisco, Atlys asks travelers a short set of questions and then automates form-filling, document compilation (itineraries, cover letters, NOCs, flight and hotel confirmations), payment, and appointment booking against official government and embassy requirements that are refreshed monthly. It covers e-visas, visa-on-arrival, Schengen, US, UK ETA and more, and serves travelers from India, the United States, the United Kingdom, the UAE, Australia, Singapore, and Saudi Arabia. Atlys Enterprise adds group processing (up to 1,000 travelers), HRMS/payroll integrations (Workday, Rippling), concierge support, and secure passport logistics for corporate travel teams. Atlys is backed by Andreessen Horowitz (a16z), Sequoia, Accel, and others, having raised over $40M across
  multiple rounds.
image: https://www.atlys.com/static/og-01062026.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.atlys.com over HTTP; 1 tool listed.
  name: Atlys MCP Server
  slug: atlys
modified: '2026-07-18'
name: Atlys
nav: Providers
network: true
overview: 'Atlys is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Visa, Immigration, and Travel Technology.


  Atlys'' developer surface includes engineering blog, signup flow, and 16 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 16.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.19
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atlys/atlys-2026-07-25T201554.png
security:
- kind: domain-security
  name: Atlys Domain Security
  slug: atlys-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: atlys
tags:
- Company
- Travel
- Visa
- Immigration
- Travel Technology
- Consumer
- Mobile
- Enterprise
website: https://www.atlys.com/en-US
---
