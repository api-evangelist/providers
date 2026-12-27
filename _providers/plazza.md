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
- group: other
  href: https://artifacts.apis.io/plazza/hosts/plazza-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plazza-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://plazza.in/
- group: auth
  href: https://artifacts.apis.io/plazza/security/plazza-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plazza-domain-security.yml
- group: start
  title: ''
  type: Login
  url: https://plazza.in/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plazza.in/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plazza.in/privacy
- group: operate
  title: ''
  type: Support
  url: https://plazza.in/legal
- group: company
  title: ''
  type: LinkedIn
  url: https://in.linkedin.com/company/plazza-club
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/plazza.in
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://plazza.in/privacy
coverage:
  checked: '2026-12-23'
  detail: Plazza is a consumer online pharmacy whose plazza.in Next.js site, terms, privacy and legal pages name no API, developer portal or documentation host; robots.txt disallows /api/ (its private app backend) and no OpenAPI, GraphQL, MCP, llms.txt or agent card answered on plazza.in, web.plazza.in, app.plazza.in or status.plazza.in.
  evidence:
  - status: 200
    url: https://plazza.in/
  - status: 200
    url: https://plazza.in/robots.txt
  - status: 200
    url: https://plazza.in/legal
  - status: 404
    url: https://plazza.in/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Plazza is a Bengaluru-based online pharmacy and quick-commerce health app ("Health in minutes") that delivers medicines, OTC products, supplements, personal care, diabetic care, devices and Ayurveda products to serviceable addresses in Bengaluru, with prescription verification by registered pharmacists and ordering via its website, mobile app and WhatsApp. The Plazza website, app and brand are owned by Plazza Health Private Limited and operated under licence by Fuchsia Health Private Limited, the seller of record. Backed by Accel. Plazza publishes no public API or developer program.
image: https://plazza.in/images/Fullpinklogo.png
layout: provider
modified: '2026-12-23'
name: Plazza
nav: Providers
network: true
overview: 'Plazza is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharmacy, E-Commerce, and Quick Commerce.


  Plazza''s developer surface includes support and 9 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 12.1
      score: 9.9
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.97
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Plazza Domain Security
  slug: plazza-domain-security
  summary_line: TLSv1.3 · DMARC
slug: plazza
tags:
- Company
- Healthcare
- Pharmacy
- E-Commerce
- Quick Commerce
- India
- Consumer
website: https://plazza.in/
---
