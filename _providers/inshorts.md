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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/inshorts/llms/inshorts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inshorts-llms.txt
- group: other
  href: https://artifacts.apis.io/inshorts/hosts/inshorts-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inshorts-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inshorts.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://blog.inshorts.com/
- group: auth
  href: https://artifacts.apis.io/inshorts/security/inshorts-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inshorts-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inshorts/security/inshorts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inshorts-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inshorts.com
coverage:
  checked: '2026-12-04'
  detail: Inshorts provides no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://inshorts.com
  reason: no-developer-program
  state: none
created: '2026-12-04'
description: Inshorts is a mobile news platform that delivers concise, 60‑word summaries of the latest stories across a range of topics, including Indian and international news, current affairs, and lifestyle. The service curates content from over 30 partners, using AI to personalize feeds for each user. With billions of shorts served, Inshorts aims to keep readers informed quickly, supporting both English and Hindi editions and offering apps for iOS and Android.
image: https://inshorts.com/assets/images/favicon.png
layout: provider
modified: '2026-12-04'
name: Inshorts
nav: Providers
network: true
overview: 'Inshorts is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include News, Mobile, Artificial Intelligence, Summarization, and India.


  Inshorts'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.21
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 9.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inshorts/inshorts-2026-12-08T220711.png
security:
- kind: domain-security
  name: Inshorts Domain Security
  slug: inshorts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Inshorts Vulnerability Disclosure
  slug: inshorts-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: inshorts
tags:
- News
- Mobile
- Artificial Intelligence
- Summarization
- India
- Company
website: https://inshorts.com
---
