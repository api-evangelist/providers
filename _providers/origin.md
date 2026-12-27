---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Origin Agentic Access
  operation_count: 3
  slug: origin-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://airbrush.originmarkets.com/v3
  baseurl_source: declared
  description: The Trades API from Origin — 3 operation(s) for trades.
  name: Origin Trades API
  slug: origin-trades-api
artifact_total: 10
collections:
- collection_type: open
  name: Trades API
  slug: open-origin-trades-api
common:
- group: other
  href: https://artifacts.apis.io/origin/capabilities/origin-capability-edges.yml
  title: Origin Business Capability Map
  type: CapabilityMap
  url: capabilities/origin-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/origin/mcp/origin-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/origin-mcp.yml
- group: auth
  href: https://artifacts.apis.io/origin/security/origin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/origin-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/origin/agentic-access/origin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/origin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/origin/authentication/origin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/origin-authentication.yml
- group: design
  href: https://artifacts.apis.io/origin/conventions/origin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/origin-conventions.yml
- group: design
  href: https://artifacts.apis.io/origin/lifecycle/origin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/origin-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/origin/conformance/origin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/origin-conformance.yml
- group: design
  href: https://artifacts.apis.io/origin/errors/origin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/origin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/origin/data-model/origin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/origin-data-model.yml
- group: operate
  href: https://artifacts.apis.io/origin/changelog/origin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/origin-changelog.yml
- group: agent
  href: https://artifacts.apis.io/origin/llms/origin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/origin-llms.txt
- group: other
  href: https://artifacts.apis.io/origin/overlays/origin-airbrush-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/origin-airbrush-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/origin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://originmarkets.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://login2.originmarkets.com/api/v1/
- group: docs
  title: ''
  type: Documentation
  url: https://airbrush.originmarkets.com/v3/
- group: docs
  title: ''
  type: APIReference
  url: https://airbrush.originmarkets.com/v3/
- group: company
  title: ''
  type: Blog
  url: https://originmarkets.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OriginMarkets/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.originmarkets.com/
- group: operate
  title: ''
  type: Support
  url: https://originmarkets.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://originmarkets.com/privacy-policy
- group: company
  title: ''
  type: About
  url: https://originmarkets.com/about
- group: other
  href: https://artifacts.apis.io/origin/privacy/origin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/origin-privacy-policy.yml
created: '2026-07-17'
description: Origin (Origin Markets) is a digital debt capital markets (DCM) platform that automates bond issuance from front to back, connecting issuers, dealers, lawyers, and market infrastructure on a single platform. Its products cover automated transaction Documentation (termsheets and final terms with collaborative review and e-signing), Structured Notes, and a Marketplace database of 1,000+ issuers. Origin publishes a read-only Trades API and the open Airbrush "universal data language" (an ISO 20022-aligned OpenAPI specification) for post-trade straight-through processing across the ecosystem.
examples:
- key_count: 41
  name: Origin Termsheet Fixed_Rate
  slug: origin-termsheet-fixed_rate
- key_count: 41
  name: Origin Termsheet Floating_Rate
  slug: origin-termsheet-floating_rate
- key_count: 35
  name: Origin Termsheet Zero_Coupon
  slug: origin-termsheet-zero_coupon
image: https://originmarkets.com/universal/svg/social-accounts.svg
layout: provider
modified: '2026-07-20'
name: Origin
nav: Providers
network: true
overview: 'Origin publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Trades API. Tagged areas include Company, Financial Services, Capital Markets, Bond Issuance, and Debt Capital Markets.


  The Origin catalog on APIs.io includes 1 Spectral governance ruleset.


  Origin''s developer surface includes authentication, changelog, documentation, API reference, engineering blog, support, and 19 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Origin API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: origin-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 39.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.45
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 26.1
    contract_governance: 18.2
    contract_quality: 43.6
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 39.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/origin/origin-2026-08-07T190930.png
security:
- kind: authentication
  name: Origin Authentication
  slug: origin-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Origin Domain Security
  slug: origin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Fetch Origin post-trade and termsheet data
  slug: origin-fetch-post-trade-data
  url: https://artifacts.apis.io/origin/skills/origin-fetch-post-trade-data.md
slug: origin
tags:
- Company
- Financial Services
- Capital Markets
- Bond Issuance
- Debt Capital Markets
- Fixed Income
- Post-Trade
- ISO 20022
- Fintech
- Straight-Through Processing
website: https://originmarkets.com/
---
