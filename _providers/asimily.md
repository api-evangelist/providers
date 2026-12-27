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
  href: https://artifacts.apis.io/asimily/llms/asimily-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asimily-llms.txt
- group: other
  href: https://artifacts.apis.io/asimily/hosts/asimily-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asimily-hosts.yml
- group: other
  href: https://artifacts.apis.io/asimily/vendors/asimily-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asimily-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.asimily.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asimily.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://asimily.com/press/
- group: other
  title: ''
  type: Leadership
  url: https://asimily.com/about-us/leadership/
- group: company
  title: ''
  type: Blog
  url: https://asimily.com/blog/
- group: auth
  href: https://artifacts.apis.io/asimily/security/asimily-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asimily-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asimily.com/
- group: other
  href: https://artifacts.apis.io/asimily/privacy/asimily-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asimily-privacy-policy.yml
coverage:
  checked: 2026-09-26
  detail: API specification endpoints like https://api.asimily.com/openapi.json return DNS errors, providing no machine‑readable contract.
  evidence:
  - status: DNS_ERROR
    url: https://api.asimily.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: Asimily provides a proactive cyber asset defense platform that offers IoT device visibility, risk modeling, segmentation, and automated remediation. It serves industries such as healthcare, energy, financial services, and manufacturing, helping organizations continuously monitor, prioritize, and mitigate cyber risks across IT, OT, and IoT environments.
layout: provider
modified: '2026-09-26'
name: Asimily
nav: Providers
network: true
overview: 'Asimily is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IoT, Cybersecurity, Asset Management, and Risk Modeling.


  Asimily''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 10.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.55
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asimily/asimily-2026-10-11T100538.png
security:
- kind: domain-security
  name: Asimily Domain Security
  slug: asimily-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: asimily
tags:
- Company
- IoT
- Cybersecurity
- Asset Management
- Risk Modeling
website: https://asimily.com/
---
