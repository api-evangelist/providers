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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/voicemodsl/llms/voicemodsl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voicemodsl-llms.txt
- group: auth
  href: https://artifacts.apis.io/voicemodsl/well-known/voicemodsl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voicemodsl-security.txt
- group: agent
  href: https://artifacts.apis.io/voicemodsl/well-known/voicemodsl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voicemodsl-well-known.yml
- group: other
  href: https://artifacts.apis.io/voicemodsl/hosts/voicemodsl-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/voicemodsl-hosts.yml
- group: other
  href: https://artifacts.apis.io/voicemodsl/vendors/voicemodsl-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/voicemodsl-vendors.yml
- group: build
  href: https://artifacts.apis.io/voicemodsl/packages/voicemodsl-packages.yml
  title: ''
  type: SDKs
  url: packages/voicemodsl-packages.yml
- group: build
  href: https://artifacts.apis.io/voicemodsl/packages/voicemodsl-packages.yml
  title: ''
  type: Packages
  url: packages/voicemodsl-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.voicemod.net/en/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://support.voicemod.net/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.voicemod.net/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voicemod.net/en/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.voicemod.net/en/developers/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/voicemod
- group: auth
  href: https://artifacts.apis.io/voicemodsl/security/voicemodsl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voicemodsl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.voicemod.net
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://support.voicemod.net/mcp
  - status: 200
    url: https://www.voicemod.net
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Voicemod is a real‑time voice changer and soundboard platform for gamers and creators. It offers AI‑powered voice transformation, a library of sound effects, and the Voicemod Key hardware for console integration. Over 5 million users worldwide use the service to customize their in‑game and streaming audio, with support for PC, Mac, mobile, and major game titles. The company provides developer tools and APIs for integrating voice effects into games and apps, and maintains extensive documentation, support, and community resources.
image: https://www.voicemod.net/new/wp-content/uploads/2024/09/def-feat-e1730565560273.png
layout: provider
modified: '2026-12-24'
name: Voicemod
nav: Providers
network: true
overview: 'Voicemod is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Voice, Gaming, Artificial Intelligence, and Audio.


  Voicemod''s developer surface includes support and 14 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    base: 17.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Voicemod Domain Security
  slug: voicemodsl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: voicemodsl
tags:
- Company
- Voice
- Gaming
- Artificial Intelligence
- Audio
- SDK
website: https://www.voicemod.net
---
