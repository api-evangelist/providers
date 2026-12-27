---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Access TrueClicks data via REST endpoints as described in the Help Center article.
  name: TrueClicks REST API
  slug: trueclicks-rest-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/trueclicks-com/plans/trueclicks-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trueclicks-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.trueclicks.com/security
- group: auth
  href: https://artifacts.apis.io/trueclicks-com/authentication/trueclicks-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trueclicks-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/trueclicks-com/llms/trueclicks-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trueclicks-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/trueclicks-com/well-known/trueclicks-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trueclicks-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/trueclicks-com/well-known/trueclicks-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trueclicks-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trueclicks-com/hosts/trueclicks-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trueclicks-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trueclicks-com/vendors/trueclicks-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trueclicks-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trueclicks.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.trueclicks.com/en/
- group: auth
  title: ''
  type: Security
  url: https://www.trueclicks.com/security
- group: operate
  title: ''
  type: Roadmap
  url: https://roadmap.trueclicks.com/roadmap/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trueclicks.com/privacy-notice
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trueclicks.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.trueclicks.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.trueclicks.com/en/articles/15080110-claude-ai-how-to-connect-mcps-securely-advanced-setup
- group: docs
  title: ''
  type: Documentation
  url: https://help.trueclicks.com/
- group: auth
  href: https://artifacts.apis.io/trueclicks-com/security/trueclicks-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trueclicks-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trueclicks-com/security/trueclicks-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trueclicks-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trueclicks.com/
coverage:
  checked: '2026-11-27'
  detail: Documentation requires a data connector key and does not expose a public OpenAPI spec.
  evidence:
  - status: 404
    url: https://api.trueclicks.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: TrueClicks provides award‑winning PPC management software that delivers daily recommendations, simplifies paid‑search management, and boosts performance across all ad accounts. The platform monitors, analyzes, and optimizes campaigns in one place, helping marketers increase ROI and streamline workflow.
image: https://cdn.prod.website-files.com/668da27671e7560519f2718b/66a01b5bb7f5ef3abe8db9ac_Open%20Graph.avif
layout: provider
modified: '2026-11-27'
name: TrueClicks
nav: Providers
network: true
overview: 'TrueClicks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PPC, Marketing, Advertising, and Software-as-a-Service.


  TrueClicks'' developer surface includes authentication, support, pricing, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
plans:
- name: TrueClicks Plans Pricing
  plan_count: 18
  slug: trueclicks-com-plans-pricing
random_paper: 5
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 30.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.73
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 31.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TrueClicks Authentication
  slug: trueclicks-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TrueClicks Domain Security
  slug: trueclicks-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: TrueClicks Trust Center
  slug: trueclicks-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: trueclicks-com
tags:
- Company
- PPC
- Marketing
- Advertising
- Software-as-a-Service
website: https://www.trueclicks.com/
---
