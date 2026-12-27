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
- group: operate
  href: https://artifacts.apis.io/hesperan-com/changelog/hesperan-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hesperan-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/hesperan-com/llms/hesperan-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hesperan-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/hesperan-com/well-known/hesperan-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hesperan-com-security.txt
- group: agent
  href: https://artifacts.apis.io/hesperan-com/well-known/hesperan-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hesperan-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hesperan-com/hosts/hesperan-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hesperan-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/hesperan-com/packages/hesperan-com-packages.yml
  title: ''
  type: SDKs
  url: packages/hesperan-com-packages.yml
- group: build
  href: https://artifacts.apis.io/hesperan-com/packages/hesperan-com-packages.yml
  title: ''
  type: Packages
  url: packages/hesperan-com-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://hesperan.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://hesperan.com/bots/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Hesperan
- group: auth
  href: https://artifacts.apis.io/hesperan-com/security/hesperan-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hesperan-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hesperan-com/security/hesperan-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hesperan-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hesperan.com/
- group: docs
  title: ''
  type: Documentation
  url: https://hesperan.com/bots/server
- group: operate
  title: ''
  type: Support
  url: https://hesperan.com/blobling/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hesperan.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hesperan.com/legal/bots-terms
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found after probing known endpoints.
  evidence:
  - status: 404
    url: https://api.hesperan.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Hesperan provides self-hosted AI bots that let users run their own language models with customizable subscriptions and rules. The platform supports multiple operating systems and devices, offering features like daily briefings, team approvals, and integration with email and calendar. Users can manage bots, view analytics, and ensure data privacy as chats never leave the server. Hesperan targets developers and enterprises seeking on‑premise AI solutions with flexible pricing and open‑source friendliness.
image: https://hesperan.com/og/opengraph-image-home-windows.png?v=bfd3f56f160d
layout: provider
modified: '2026-11-11'
name: Hesperan
nav: Providers
network: true
overview: 'Hesperan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Bots, Self-Hosted, and Enterprise.


  Hesperan''s developer surface includes changelog, documentation, support, and 14 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 17.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.54
  coverage:
    artifact_dirs: 12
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
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hesperan-com/hesperan-com-2026-12-08T214453.png
security:
- kind: domain-security
  name: Hesperan Domain Security
  slug: hesperan-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hesperan Vulnerability Disclosure
  slug: hesperan-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hesperan-com
tags:
- Company
- Artificial Intelligence
- Bots
- Self-Hosted
- Enterprise
- Open Source
website: https://hesperan.com/
---
