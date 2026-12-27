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
    markdown_negotiation: true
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
  score: 18.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://rohirrim.ai/
- group: company
  title: ''
  type: Blog
  url: https://rohirrim.ai/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rohirrim.ai/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.rohirrim.ai/
- group: agent
  href: https://artifacts.apis.io/rohirrim/llms/rohirrim-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rohirrim-llms.txt
- group: auth
  href: https://artifacts.apis.io/rohirrim/security/rohirrim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rohirrim-domain-security.yml
- group: other
  href: https://artifacts.apis.io/rohirrim/privacy/rohirrim-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rohirrim-privacy-policy.yml
created: '2026-07-17'
description: Rohirrim is an AI-native Unified Acquisition Platform that automates and accelerates government procurement for both agencies and contractors. Its UnifiedAcquire product helps government agencies manage procurements from market research through award by automating acquisition documents and centralizing institutional knowledge, while UnifiedRespond (RohanRFP) helps companies identify, match, and draft RFP responses faster and at lower cost. The company targets federal agencies, government contractors, Fortune 500 firms, and healthcare organizations, and is backed by Bessemer Venture Partners and Insight Partners. Rohirrim publishes no public developer API surface today; this profile captures its public web, content, and security-posture footprint.
image: https://rohirrim.ai/wp-content/uploads/2026/05/ROHIRRIM-Featured.webp
layout: provider
modified: '2026-07-21'
name: Rohirrim
nav: Providers
network: true
overview: 'Rohirrim is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Government, Procurement, and Acquisition.


  Rohirrim''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 13.3
      score: 11.9
      weight: 0.15
    base: 9.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.61
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rohirrim/rohirrim-2026-09-02T154052.png
security:
- kind: domain-security
  name: Rohirrim Domain Security
  slug: rohirrim-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Rohirrim Trust Center
  slug: rohirrim-trust-center
  summary_line: trust center published
slug: rohirrim
tags:
- Company
- Artificial Intelligence
- Government
- Procurement
- Acquisition
- Proposals
- RFP
- GovTech
website: https://rohirrim.ai/
---
