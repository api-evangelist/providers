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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://touchcast.com/security
- group: other
  href: https://artifacts.apis.io/touchcast/hosts/touchcast-hosts.yml
  title: ''
  type: Hosts
  url: hosts/touchcast-hosts.yml
- group: other
  href: https://artifacts.apis.io/touchcast/vendors/touchcast-vendors.yml
  title: ''
  type: Vendors
  url: vendors/touchcast-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://touchcast.com/terms
- group: auth
  title: ''
  type: Security
  url: https://touchcast.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://touchcast.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://touchcast.com/newsroom
- group: company
  title: ''
  type: Blog
  url: https://touchcast.com/blog
- group: auth
  href: https://artifacts.apis.io/touchcast/security/touchcast-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/touchcast-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/touchcast/security/touchcast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/touchcast-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://touchcast.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://touchcast.com
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Touchcast provides a generative AI platform that enables immersive, multi‑modal experiences across enterprises. Their solutions include Genything for content creation, CogCache for AI inference acceleration, and a suite of tools for financial services, automotive, e‑commerce, learning, and public sector clients. The company partners with Microsoft and Accenture to deliver scalable AI infrastructure, emphasizing security, compliance, and sustainability. Touchcast aims to transform how organizations build and deliver AI‑driven digital experiences.
layout: provider
modified: '2026-12-17'
name: Touchcast
nav: Providers
network: true
overview: 'Touchcast is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Generative AI, Content Creation, Conversational Web, and AI Infrastructure.


  Touchcast''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    base: 11.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.48
  coverage:
    artifact_dirs: 10
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 37.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Touchcast Domain Security
  slug: touchcast-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Touchcast Trust Center
  slug: touchcast-trust-center
  summary_line: SOC 2, GDPR, CSA STAR
slug: touchcast
tags:
- Generative AI
- Content Creation
- Conversational Web
- AI Infrastructure
website: https://touchcast.com
---
