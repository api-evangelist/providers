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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Typefully Agentic Access
  operation_count: 1
  slug: typefully-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Public API for managing drafts, social sets and publishing.
  name: Typefully API
  slug: typefully-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/typefully-com/agentic-access/typefully-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/typefully-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/typefully-com/rules/typefully-com-rules.yml
  title: ''
  type: Spectral
  url: rules/typefully-com-rules.yml
- group: operate
  href: https://artifacts.apis.io/typefully-com/changelog/typefully-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/typefully-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/typefully-com/errors/typefully-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/typefully-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/typefully-com/conformance/typefully-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/typefully-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/typefully-com/llms/typefully-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/typefully-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/typefully-com/well-known/typefully-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/typefully-com-support-security.txt
- group: agent
  href: https://artifacts.apis.io/typefully-com/well-known/typefully-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/typefully-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/typefully-com/hosts/typefully-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/typefully-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/typefully-com/vendors/typefully-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/typefully-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/typefully-com/packages/typefully-com-packages.yml
  title: ''
  type: SDKs
  url: packages/typefully-com-packages.yml
- group: build
  href: https://artifacts.apis.io/typefully-com/packages/typefully-com-packages.yml
  title: ''
  type: Packages
  url: packages/typefully-com-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://typefully.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://typefully.com/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.typefully.com`
- group: auth
  href: https://artifacts.apis.io/typefully-com/security/typefully-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/typefully-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://typefully.com/
- group: docs
  title: ''
  type: Documentation
  url: https://typefully.com/docs/api.md
- group: docs
  title: ''
  type: APIReference
  url: https://api.typefully.com/v2/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://typefully.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.typefully.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.typefully.com/en/articles/8718440-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://support.typefully.com/en/articles/8718444-privacy-policy
created: '2026-11-27'
description: Typefully is a social media publishing and scheduling platform that enables creators and businesses to draft, schedule, and publish posts across multiple networks including X (Twitter), LinkedIn, Threads, Bluesky, Mastodon, and Instagram. It offers analytics, automation tools, and AI‑assisted features to help users grow their audience and streamline their social media workflow.
image: https://typefully.com/cards/card.png
layout: provider
modified: '2026-11-27'
name: Typefully
nav: Providers
network: true
overview: 'Typefully is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Scheduling, Analytics, and Automation.


  The Typefully catalog on APIs.io includes 1 Spectral governance ruleset.


  Typefully''s developer surface includes changelog, pricing, documentation, API reference, engineering blog, support, and 17 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Typefully API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: typefully-com-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 25.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.13
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.1
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Typefully Domain Security
  slug: typefully-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: typefully-com
tags:
- Company
- Social Media
- Scheduling
- Analytics
- Automation
website: https://typefully.com/
---
