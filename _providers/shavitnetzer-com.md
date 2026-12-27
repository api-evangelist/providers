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
- group: operate
  href: https://artifacts.apis.io/shavitnetzer-com/changelog/shavitnetzer-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/shavitnetzer-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/shavitnetzer-com/llms/shavitnetzer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shavitnetzer-com-llms.txt
- group: other
  href: https://artifacts.apis.io/shavitnetzer-com/hosts/shavitnetzer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shavitnetzer-com-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloud.google.com/docs/get-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.google.com/
- group: auth
  href: https://artifacts.apis.io/shavitnetzer-com/security/shavitnetzer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shavitnetzer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shavitnetzer.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.google.com/terms
coverage:
  checked: '2026-11-24'
  detail: The provider's website returns HTML without any machine‑readable API specification.
  evidence:
  - status: 404
    url: https://shavitnetzer.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Shavit Netzer operates the Shavit Community service, offering a platform for community engagement, newsletters, and updates. The site features a sign‑up form for email updates, contact information, and links to Google’s privacy policy and terms of service. It appears to be a web‑based community hub managed by Shavit Netzer, with a focus on user communication and data protection compliance.
image: https://img1.wsimg.com/isteam/getty/2190640329
layout: provider
modified: '2026-11-24'
name: Shavit Netzer
nav: Providers
network: true
overview: 'Shavit Netzer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Community, Platform, Newsletters, Engagement, and Web.


  Shavit Netzer''s developer surface includes changelog, getting-started guide, documentation, and 6 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance: null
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
security:
- kind: domain-security
  name: Shavit Netzer Domain Security
  slug: shavitnetzer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shavitnetzer-com
tags:
- Community
- Platform
- Newsletters
- Engagement
- Web
website: https://shavitnetzer.com/
---
