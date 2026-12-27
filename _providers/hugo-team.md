---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
- description: AI-powered customer support API
  name: Hugo API
  slug: hugo-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/hugo-team/hosts/hugo-team-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hugo-team-hosts.yml
- group: other
  href: https://artifacts.apis.io/hugo-team/vendors/hugo-team-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hugo-team-vendors.yml
- group: build
  href: https://artifacts.apis.io/hugo-team/packages/hugo-team-packages.yml
  title: ''
  type: SDKs
  url: packages/hugo-team-packages.yml
- group: build
  href: https://artifacts.apis.io/hugo-team/packages/hugo-team-packages.yml
  title: ''
  type: Packages
  url: packages/hugo-team-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hugo.ai/
- group: auth
  href: https://artifacts.apis.io/hugo-team/security/hugo-team-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hugo-team-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hugo.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hugoai
coverage:
  checked: '2026-10-29'
  detail: The provider's documentation site is a JavaScript‑rendered single‑page app, so no machine‑readable spec is available.
  evidence:
  - status: 200
    url: https://hugo.ai/en/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: Hugo AI is an AI‑powered customer support agent that resolves tickets faster, automates repetitive tasks, and serves customers 24/7. It connects to business tools via the Model Context Protocol (MCP), enabling real‑time data access and actions. Hugo offers a no‑code interface for quick deployment, supports multiple large language models, and provides enterprise‑grade encryption, EU data residency, and compliance. The platform includes performance analytics, customizable routing, and seamless integration with helpdesks, knowledge bases, and CRMs, helping teams reduce support workload and improve satisfaction.
image: https://hugo.ai/_ipx/s_92x28/common/logos/logo_full_white.svg
layout: provider
modified: '2026-10-29'
name: Hugo
nav: Providers
network: true
overview: Hugo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Customer Service, Software-as-a-Service, Automation, and Enterprise.
random_paper: 23
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 9.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.78
  coverage:
    artifact_dirs: 20
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hugo-team/hugo-team-2026-11-03T133523.png
security:
- kind: authentication
  name: Hugo Authentication
  slug: hugo-team-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Hugo Domain Security
  slug: hugo-team-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hugo-team
tags:
- Artificial Intelligence
- Customer Service
- Software-as-a-Service
- Automation
- Enterprise
website: https://hugo.ai/
---
