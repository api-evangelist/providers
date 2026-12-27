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
api_count: 1
apis:
- description: SideFX provides cloud rendering and asset management APIs, documented at the developer portal.
  name: SideFX API
  slug: sidefx-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/sidefx?type=team&view_policy=true
- group: agent
  href: https://artifacts.apis.io/sidefx/llms/sidefx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sidefx-llms.txt
- group: auth
  href: https://artifacts.apis.io/sidefx/well-known/sidefx-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sidefx-security.txt
- group: agent
  href: https://artifacts.apis.io/sidefx/well-known/sidefx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sidefx-well-known.yml
- group: other
  href: https://artifacts.apis.io/sidefx/hosts/sidefx-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sidefx-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sidefx.com/legal/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.sidefx.com/Support/licensing/
- group: start
  title: ''
  type: Sandbox
  url: https://www.sidefx.com/gallery/playground/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sidefx.com/legal/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.sidefx.com/company/press/
- group: start
  title: ''
  type: Login
  url: https://www.sidefx.com/login/yahoo-oauth2/?next=/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.sidefx.com/changelog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sidefx.com/
- group: auth
  href: https://artifacts.apis.io/sidefx/security/sidefx-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sidefx-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sidefx/security/sidefx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sidefx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sidefx.com
coverage:
  checked: '2026-12-21'
  detail: Documentation is publicly accessible but provides no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.sidefx.com/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-21'
description: SideFX develops Houdini, a leading 3D animation, visual effects, and rendering software used by film, TV, games, and design industries. The company provides extensive documentation, tutorials, and support for artists and developers, and offers APIs for cloud rendering, asset management, and integration with pipelines.
image: https://static.sidefx.com/images/apple-touch-icon.png
layout: provider
modified: '2026-12-21'
name: SideFX
nav: Providers
network: true
overview: 'SideFX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D, Animation, Visual Effects, and Houdini.


  SideFX''s developer surface includes support, sandbox, changelog, documentation, and 12 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 20.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 76.8
    operational_transparency: 23.8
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SideFX Domain Security
  slug: sidefx-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SideFX Vulnerability Disclosure
  slug: sidefx-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: sidefx
tags:
- Company
- 3D
- Animation
- Visual Effects
- Houdini
website: https://www.sidefx.com
---
