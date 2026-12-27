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
  href: https://artifacts.apis.io/mandl/llms/mandl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mandl-llms.txt
- group: other
  href: https://artifacts.apis.io/mandl/hosts/mandl-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mandl-hosts.yml
- group: other
  href: https://artifacts.apis.io/mandl/vendors/mandl-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mandl-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mandl/security/mandl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mandl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mandl.ai/
- group: company
  title: ''
  type: AboutPage
  url: https://mandl.ai/about
- group: company
  title: ''
  type: Newsroom
  url: https://mandl.ai/news/introducing-mandl
- group: company
  title: ''
  type: Careers
  url: https://mandl.ai/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mandl.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mandl.ai/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mandlhq
- group: company
  title: ''
  type: Twitter
  url: https://x.com/mandlhq
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://mandl.ai/
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Mandl is an AI company rebuilding the engine of commercial insurance, headquartered in San Francisco and backed by General Catalyst, Lightspeed Venture Partners, and Valor Equity Partners. Mandl is a parent organization for three AI-native operating businesses - Nirvana, an insurer pricing commercial trucking risk from telematics and claims outcomes; Vega, a claims administrator built to resolve claims faster than the industry standard; and Cooper, an operations platform for agencies, brokerages, MGAs, and carriers that automates everyday back-office work such as certificates of insurance and driver additions.
image: https://mandl.ai/opengraph-image.jpg
layout: provider
modified: '2026-12-24'
name: Mandl
nav: Providers
network: true
overview: Mandl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Commercial Insurance, Artificial Intelligence, and Claims Administration.
random_paper: 4
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 16.6
      score: 9.1
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.99
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mandl Domain Security
  slug: mandl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mandl
tags:
- Company
- Insurance
- Commercial Insurance
- Artificial Intelligence
- Claims Administration
- Underwriting
website: https://mandl.ai/
---
