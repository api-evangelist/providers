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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/oxipital-ai/llms/oxipital-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oxipital-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/oxipital-ai/well-known/oxipital-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oxipital-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/oxipital-ai/hosts/oxipital-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oxipital-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/oxipital-ai/vendors/oxipital-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oxipital-ai-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://www.oxipitalai.com/sandbox/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oxipitalai.com/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://www.oxipitalai.com/leadership/
- group: auth
  href: https://artifacts.apis.io/oxipital-ai/security/oxipital-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oxipital-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oxipitalai.com/
- group: other
  href: https://artifacts.apis.io/oxipital-ai/privacy/oxipital-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oxipital-ai-privacy-policy.yml
coverage:
  checked: '2026-10-23'
  detail: No public developer documentation or API specifications were found on the provider's website.
  evidence:
  - status: 200
    url: https://www.oxipitalai.com/
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: Oxipital AI provides AI-powered computer vision solutions that enable developers to integrate advanced image and video analysis into their applications. Their platform offers APIs for object detection, scene understanding, and visual search, targeting industries such as retail, security, and autonomous systems. Founded in 2022, Oxipital AI leverages deep learning models to deliver scalable, real-time visual insights, with a focus on privacy and on-device processing where possible. The company is backed by Scale Venture Partners and aims to democratize access to cutting‑edge visual AI technology for developers worldwide.
layout: provider
modified: '2026-10-23'
name: Oxipital AI
nav: Providers
network: true
overview: 'Oxipital AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Computer Vision, and Developer Tools.


  Oxipital AI''s developer surface includes sandbox and 9 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.76
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oxipital-ai/oxipital-ai-2026-11-03T140834.png
security:
- kind: domain-security
  name: Oxipital AI Domain Security
  slug: oxipital-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: oxipital-ai
tags:
- Company
- Artificial Intelligence
- Computer Vision
- Developer Tools
website: https://www.oxipitalai.com/
---
