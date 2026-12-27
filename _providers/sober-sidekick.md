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
  href: https://artifacts.apis.io/sober-sidekick/llms/sober-sidekick-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sober-sidekick-llms.txt
- group: other
  href: https://artifacts.apis.io/sober-sidekick/hosts/sober-sidekick-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sober-sidekick-hosts.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.sobersidekick.com/
- group: auth
  href: https://artifacts.apis.io/sober-sidekick/security/sober-sidekick-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sober-sidekick-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sobersidekick.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sobersidekick.com/how-it-works
- group: docs
  title: ''
  type: Documentation
  url: https://sobersidekick.com/story
- group: operate
  title: ''
  type: FAQ
  url: https://sobersidekick.com/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sobersidekick.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sobersidekick.com/terms
- group: other
  title: ''
  type: CookiePolicy
  url: https://sobersidekick.com/cookie-policy
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 200
    url: https://sobersidekick.com/how-it-works
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Sober Sidekick provides a 24/7 peer‑support platform for people recovering from addiction. The service offers free, anonymous, real‑time chat with trained volunteers via a mobile app available on iOS and Android. Users can share their experiences, receive empathetic responses, and access resources such as recovery care, telehealth, and community stories. The platform emphasizes anonymity, no waiting lists, and rapid human interaction, aiming to ensure every post receives a response. It is operated by Empathy Health Technologies, Inc. and is positioned as a supportive companion for individuals seeking sobriety and ongoing recovery assistance.
image: https://sobersidekick.com/images/og-default.jpg
layout: provider
modified: '2026-12-22'
name: Sober Sidekick
nav: Providers
network: true
overview: 'Sober Sidekick is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Recovery, Peer Support, and Mobile App.


  Sober Sidekick''s developer surface includes documentation, FAQ, and 9 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.15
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
    developer_ergonomics: 18.6
    discoverability: 55.4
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
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sober Sidekick Domain Security
  slug: sober-sidekick-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sober-sidekick
tags:
- Company
- Health
- Recovery
- Peer Support
- Mobile App
website: https://sobersidekick.com/
---
