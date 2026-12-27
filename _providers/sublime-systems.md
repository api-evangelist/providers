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
- group: company
  title: ''
  type: Website
  url: https://sublime-systems.com
- group: company
  title: ''
  type: Blog
  url: https://sublime-systems.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://sublime-systems.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sublime-systems.com/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://sublime-systems.com/build/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sublime-cement/
- group: company
  title: ''
  type: Careers
  url: https://jobs.lever.co/SublimeSystems
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/sublime-systems-stock
- group: auth
  href: https://artifacts.apis.io/sublime-systems/security/sublime-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sublime-systems-domain-security.yml
- group: other
  href: https://artifacts.apis.io/sublime-systems/privacy/sublime-systems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sublime-systems-privacy-policy.yml
coverage:
  checked: '2026-09-18'
  detail: Sublime Systems manufactures low-carbon cement sold through general-contractor distribution partners; sublime-systems.com is a WordPress marketing site with no developer section, and every OpenAPI, GraphQL, llms.txt, agent-card and /.well-known/ path probed on it returned 404.
  evidence:
  - status: 200
    url: https://sublime-systems.com/
  - status: 404
    url: https://sublime-systems.com/developers
  - status: 404
    url: https://sublime-systems.com/openapi.json
  - status: 404
    url: https://sublime-systems.com/.well-known/agent-card.json
  - status: 404
    url: https://sublime-systems.com/.well-known/security.txt
  reason: not-a-software-company
  state: none
created: '2026-09-18'
description: Sublime Systems is a Somerville, Massachusetts cement manufacturer spun out of MIT that makes Sublime Cement, a low-carbon replacement for ordinary portland cement. Its ambient-temperature electrochemical "refinery for rocks" process extracts reactive calcium and silicates from low-value rocks and industrial byproducts and blends them into an ASTM-compliant cement that drops into existing concrete mix designs and equipment. The company sells through general-contractor distribution partners and publishes no developer program, API, SDK or machine-readable contract of any kind.
image: https://sublime-systems.com/wp-content/uploads/2025/05/image-3.jpg
layout: provider
modified: '2026-09-18'
name: Sublime Systems
nav: Providers
network: true
overview: 'Sublime Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cement, Construction Materials, Climate Tech, and Decarbonization.


  Sublime Systems'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.46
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sublime-systems/sublime-systems-2026-10-11T130432.png
security:
- kind: domain-security
  name: Sublime Systems Domain Security
  slug: sublime-systems-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sublime-systems
tags:
- Company
- Cement
- Construction Materials
- Climate Tech
- Decarbonization
- Manufacturing
- Electrochemistry
website: https://sublime-systems.com
---
