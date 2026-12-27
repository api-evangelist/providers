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
  href: https://artifacts.apis.io/sonexhealth/llms/sonexhealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sonexhealth-llms.txt
- group: other
  href: https://artifacts.apis.io/sonexhealth/hosts/sonexhealth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sonexhealth-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://www.sonexhealth.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.sonexhealth.com/about/leadership/
- group: auth
  href: https://artifacts.apis.io/sonexhealth/security/sonexhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonexhealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sonexhealth.com
- group: operate
  title: ''
  type: Support
  url: https://www.sonexhealth.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.sonexhealth.com/news-and-insights/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sonexhealth.com/terms-and-conditions-of-sale/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sonexhealth.com/privacy-policy/
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host.
  evidence:
  - status: 0
    url: https://api.sonexhealth.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Sonex Health is an ultrasound‑guided medical technology company that develops minimally invasive solutions for carpal tunnel syndrome and trigger finger. The firm offers physician training, educational institutes, and patient resources, and operates from its headquarters in Eagan, Minnesota. It focuses on improving safety, reducing procedure invasiveness, and lowering healthcare costs through real‑time ultrasound guidance.
image: https://www.sonexhealth.com/wp-content/uploads/2020/09/sonex_og_image.jpg
layout: provider
modified: '2026-12-22'
name: Sonexhealth
nav: Providers
network: true
overview: 'Sonexhealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Ultrasound Devices, Musculoskeletal, Medical Training, and Orthopedics.


  Sonexhealth''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sonexhealth Domain Security
  slug: sonexhealth-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sonexhealth
tags:
- Ultrasound Devices
- Musculoskeletal
- Medical Training
- Orthopedics
website: https://www.sonexhealth.com
---
