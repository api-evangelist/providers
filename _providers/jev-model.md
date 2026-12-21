---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/jev-model/llms/jev-model-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jev-model-llms.txt
- group: other
  href: https://artifacts.apis.io/jev-model/hosts/jev-model-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jev-model-hosts.yml
- group: other
  href: https://artifacts.apis.io/jev-model/vendors/jev-model-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jev-model-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jevmodel.net/terms-of-service
- group: start
  title: ''
  type: Sandbox
  url: https://jevmodel.net/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jevmodel.net/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://jevmodel.net/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jev-ai
- group: company
  title: ''
  type: Blog
  url: https://jevmodel.net/blog
- group: auth
  href: https://artifacts.apis.io/jev-model/security/jev-model-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jev-model-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jevmodel.net
- group: docs
  title: ''
  type: Documentation
  url: https://jevmodel.net/docs
coverage:
  checked: '2026-12-14'
  detail: Documentation is served as a client‑side SPA with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://jevmodel.net/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Jev Model provides a free, unlimited AI decision model API that enables developers to integrate structured decision-making into their applications. The platform offers a playground for testing, comprehensive documentation, pricing details, and a blog with updates. It supports multiple languages and requires an API key for access, with no waitlist.
image: https://jevmodel.net/og.png
layout: provider
modified: '2026-12-14'
name: Jev Model
nav: Providers
network: true
overview: 'Jev Model is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Decision-Making, and Free.


  Jev Model''s developer surface includes sandbox, pricing, engineering blog, documentation, and 8 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 15.1
      score: 8.2
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 46.4
    operational_transparency: 4.8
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
    score: 8.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Jev Model Domain Security
  slug: jev-model-domain-security
  summary_line: TLSv1.3
slug: jev-model
tags:
- Company
- Artificial Intelligence
- Decision-Making
- Free
website: https://jevmodel.net
---
