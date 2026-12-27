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
  href: https://artifacts.apis.io/vinco/hosts/vinco-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vinco-hosts.yml
- group: other
  href: https://artifacts.apis.io/vinco/vendors/vinco-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vinco-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vinco/security/vinco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vinco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vincoed.com
- group: agent
  href: https://artifacts.apis.io/vinco/llms/vinco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vinco-llms.txt
- group: start
  title: ''
  type: Login
  url: https://estudia.vincoed.com/login
- group: start
  title: ''
  type: SignUp
  url: https://estudia.vincoed.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vincoed.com/VincoedT&C.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vincoed.com/aviso-privacidad.pdf
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.vincoed.com/preguntas-frecuentes
- group: operate
  title: ''
  type: Support
  url: https://www.vincoed.com/contactanos
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.vincoed.com/aviso-privacidad.pdf
coverage:
  checked: '2026-12-24'
  detail: Vinco is a corporate scholarship and training services company whose site (vincoed.com, 12 sitemap pages plus its own llms.txt) names no API, developer docs or contract, and its estudia.vincoed.com student platform is a login-only web app.
  evidence:
  - status: 200
    url: https://www.vincoed.com
  - status: 200
    url: https://www.vincoed.com/llms.txt
  - status: 200
    url: https://www.vincoed.com/sitemap.xml
  - status: 307
    url: https://estudia.vincoed.com
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Vinco (Vincoed) is a Monterrey, Mexico-based, B Corp certified, Y Combinator-backed corporate education benefits company. It runs corporate scholarship programs with partner universities such as Tecmilenio, Anahuac and UANE, designs custom employee training (languages, Excel, AI and digital skills, soft skills), manages scholarship calls for HR teams and corporate foundations, and consolidates enrollment and payments to education providers into a single contract and invoice for companies in Mexico and Latin America. Vinco publishes no public API or developer program; its student platform at estudia.vincoed.com is a login-only web application.
image: https://vincoed.com/assets/images/home/vinco-home.png
layout: provider
modified: '2026-12-24'
name: Vinco
nav: Providers
network: true
overview: 'Vinco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Corporate Training, Scholarships, and Employee Benefits.


  Vinco''s developer surface includes signup flow, support, and 10 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 18.4
      score: 14.4
      weight: 0.15
    base: 12.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.42
  coverage:
    artifact_dirs: 7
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
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vinco Domain Security
  slug: vinco-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vinco
tags:
- Company
- Education
- Corporate Training
- Scholarships
- Employee Benefits
- Human Resources
- Mexico
website: https://www.vincoed.com
---
