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
  href: https://artifacts.apis.io/ai-for-av-com/llms/ai-for-av-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ai-for-av-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ai-for-av-com/hosts/ai-for-av-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ai-for-av-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ai-for-av-com/vendors/ai-for-av-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ai-for-av-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ai-for-av.com/privacy
- group: auth
  href: https://artifacts.apis.io/ai-for-av-com/security/ai-for-av-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-for-av-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ai-for-av.com/
- group: other
  href: https://artifacts.apis.io/ai-for-av-com/privacy/ai-for-av-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ai-for-av-com-privacy-policy.yml
coverage:
  checked: '2026-11-01'
  detail: No public API specifications or developer documentation were found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.ai-for-av.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-01'
description: AV女優判定AI provides an AI-powered service that identifies adult video actresses from package images or screenshots with high accuracy. The Japanese website offers a searchable database of performers, leveraging machine learning to match visual inputs to actress names. It includes affiliate links and adult content warnings, targeting users over 18. The service aims to streamline content management and fan identification in the adult entertainment industry.
image: https://ai-for-av.com/android-chrome-512x512.png
layout: provider
modified: '2026-11-01'
name: AV女優判定AI
nav: Providers
network: true
overview: AV女優判定AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Adult, Artificial Intelligence, Video, Japanese, and Entertainment.
random_paper: 38
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.66
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ai-for-av-com/ai-for-av-com-2026-12-08T092005.png
security:
- kind: domain-security
  name: AV女優判定AI Domain Security
  slug: ai-for-av-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ai-for-av-com
tags:
- Adult
- Artificial Intelligence
- Video
- Japanese
- Entertainment
website: https://ai-for-av.com/
---
