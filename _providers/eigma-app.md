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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Eigma provides a personal knowledge‑management platform with an API documented at https://eigma.app/docs. No machine‑readable spec was found.
  name: Eigma API
  slug: eigma-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/eigma-app/well-known/eigma-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eigma-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/eigma-app/hosts/eigma-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eigma-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/eigma-app/vendors/eigma-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eigma-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/eigma-app/security/eigma-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eigma-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eigma.app/
- group: docs
  title: ''
  type: Documentation
  url: https://eigma.app/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://eigma.app/docs/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://eigma.app/blog/
- group: company
  title: ''
  type: About
  url: https://eigma.app/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eigma.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eigma.app/terms
coverage:
  checked: '2026-11-06'
  detail: Documentation pages return JavaScript shells with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://eigma.app/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-06'
description: Eigma provides a personal knowledge‑management platform that files what you learn into a personal wiki and creates a living map of your knowledge. It runs in the browser, keeping your data on your device, and integrates with AI assistants like ChatGPT and Claude to help you recall information before you forget it. The service offers features such as automated note organization, spaced‑repetition reminders, and seamless syncing across devices, all while ensuring your data remains private and under your control.
image: https://eigma.app/og.png
layout: provider
modified: '2026-11-06'
name: Eigma
nav: Providers
network: true
overview: 'Eigma is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Knowledge Management, Personal Wiki, AI Integration, Privacy, and Browser-Based.


  Eigma''s developer surface includes documentation, getting-started guide, engineering blog, and 8 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.11
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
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
security:
- kind: domain-security
  name: Eigma Domain Security
  slug: eigma-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: eigma-app
tags:
- Knowledge Management
- Personal Wiki
- AI Integration
- Privacy
- Browser-Based
website: https://eigma.app/
---
