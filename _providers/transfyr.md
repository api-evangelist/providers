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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/transfyr/llms/transfyr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transfyr-llms.txt
- group: other
  href: https://artifacts.apis.io/transfyr/hosts/transfyr-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/transfyr-hosts.yml
- group: other
  href: https://artifacts.apis.io/transfyr/vendors/transfyr-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/transfyr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/transfyr/security/transfyr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transfyr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.transfyr.ai/
- group: company
  title: ''
  type: Newsroom
  url: https://www.transfyr.ai/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.transfyr.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.transfyr.ai/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.transfyr.ai/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/transfyrai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.transfyr.ai/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: Transfyr sells a deployed wet-lab sensor stack and models through partnerships; its site, llms.txt and sitemap list only marketing, news, careers and legal pages, with no docs, API reference or developer host (/docs 404, api./docs./developers.transfyr.ai do not resolve).
  evidence:
  - status: 200
    url: https://www.transfyr.ai/
  - status: 200
    url: https://www.transfyr.ai/llms.txt
  - status: 200
    url: https://www.transfyr.ai/sitemap.xml
  - status: 404
    url: https://www.transfyr.ai/docs
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Transfyr builds physical AI for science: it deploys a multimodal sensor stack and models into wet lab environments to capture how experiments are actually performed (video, audio, instrument data, environmental conditions and protocol context), turning scientific execution into structured, observable data for reproducibility, tech transfer, training, automation and the evaluation of AI and robotics systems. Headquartered in Cambridge, Massachusetts (Transfyr Inc.), backed by General Catalyst. It does not publish a public API or developer program.'
image: https://cdn.sanity.io/images/gbfpwoho/production/17d3707b041e85ef9d0482af23ba2666423ef899-4800x2520.jpg?w=1200&h=630&fit=max&auto=format
layout: provider
modified: '2026-12-24'
name: Transfyr
nav: Providers
network: true
overview: 'Transfyr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Physical AI, Life Sciences, and Laboratory.


  Transfyr''s developer surface includes support and 10 more developer resources.'
plans:
- name: Transfyr Plans Pricing
  plan_count: 0
  slug: transfyr-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Transfyr Rate Limits
  slug: transfyr-rate-limits
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 12.1
      score: 11.0
      weight: 0.15
    base: 10.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Transfyr Domain Security
  slug: transfyr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: transfyr
tags:
- Company
- Artificial Intelligence
- Physical AI
- Life Sciences
- Laboratory
- Scientific Research
- Biotechnology
website: https://www.transfyr.ai/
---
