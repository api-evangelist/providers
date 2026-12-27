---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  href: https://artifacts.apis.io/sorting-robotics/llms/sorting-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sorting-robotics-llms.txt
- group: other
  href: https://artifacts.apis.io/sorting-robotics/hosts/sorting-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sorting-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/sorting-robotics/vendors/sorting-robotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sorting-robotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sorting-robotics/security/sorting-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sorting-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sortingrobotics.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sortingrobotics.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.sortingrobotics.com/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sortingrobotics.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sortingrobotics.com/terms-of-service
- group: operate
  title: ''
  type: Contact
  url: https://www.sortingrobotics.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.sortingrobotics.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sortingrobotics/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/sortingrobotics
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.sortingrobotics.com/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.sortingrobotics.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Sorting Robotics sells cannabis pre-roll robots and its Laka production-analytics dashboard with no developer docs, API reference or contract; /docs, /developers and /api return 404 on www.sortingrobotics.com, api.sortingrobotics.com does not resolve, and its llms.txt indexes only products and company pages.
  evidence:
  - status: 200
    url: https://www.sortingrobotics.com/llms.txt
  - status: 200
    url: https://www.sortingrobotics.com/laka
  - status: 404
    url: https://www.sortingrobotics.com/docs
  - status: 404
    url: https://www.sortingrobotics.com/developers
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Sorting Robotics provides industrial‑grade automation equipment for cannabis manufacturing, including pre‑roll filling (WavePak), hash‑hole infusion (Jiko+), kief coating (Stardust), and autonomous robot arms (Telti). The machines are built by ex‑NASA engineers in Los Angeles and are deployed by cannabis brands to increase production speed and consistency.
image: https://www.sortingrobotics.com/logos/sri-symbol-blue-192.png
layout: provider
modified: '2026-12-23'
name: Sorting Robotics
nav: Providers
network: true
overview: 'Sorting Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cannabis Automation, Pre‑roll Machines, Hash Infusion, Kief Coating, and Robotics.


  Sorting Robotics'' developer surface includes engineering blog and 14 more developer resources.'
plans:
- name: Sorting Robotics Plans Pricing
  plan_count: 0
  slug: sorting-robotics-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Sorting Robotics Rate Limits
  slug: sorting-robotics-rate-limits
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.2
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sorting Robotics Domain Security
  slug: sorting-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sorting-robotics
tags:
- Cannabis Automation
- Pre‑roll Machines
- Hash Infusion
- Kief Coating
- Robotics
- Industrial Automation
website: https://www.sortingrobotics.com/
---
