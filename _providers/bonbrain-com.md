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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/bonbrain-com/well-known/bonbrain-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bonbrain-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bonbrain-com/hosts/bonbrain-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bonbrain-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bonbrain-com/vendors/bonbrain-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bonbrain-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bonbrain.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bonbrain.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/bonbrain-com/security/bonbrain-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bonbrain-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bonbrain.com/
- group: commercial
  href: https://artifacts.apis.io/bonbrain-com/terms/bonbrain-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bonbrain-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bonbrain-com/privacy/bonbrain-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bonbrain-com-privacy-policy.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mcp.bonbrain.com/mcp
  - status: 401
    url: https://mcp.bonbrain.com/api/graphql
  - status: 200
    url: https://bonbrain.com/
  reason: partner-login
  state: gated
created: '2026-11-02'
description: Bonbrain LLC builds AI‑powered mobile applications that transform everyday tasks into seamless digital experiences. Their product suite includes BonPic, an AI photo generator; Pantry Buddy, an AI grocery‑list manager; Proof Buddy, a timestamped photo service for insurance and verification; Decora AI, an interior‑design assistant; and Fast Cleanup, an AI duplicate‑photo remover. The company emphasizes robust engineering, scalable architecture, and a focus on delivering magical, reliable user experiences across its AI‑driven apps.
layout: provider
modified: '2026-11-02'
name: Bonbrain
nav: Providers
network: true
overview: Bonbrain is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Mobile, Photography, Grocery, and Interior Design.
random_paper: 7
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 9.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 9.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bonbrain Domain Security
  slug: bonbrain-com-domain-security
  summary_line: TLSv1.3
slug: bonbrain-com
tags:
- Artificial Intelligence
- Mobile
- Photography
- Grocery
- Interior Design
website: https://bonbrain.com/
---
