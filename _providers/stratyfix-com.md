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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Revenue performance analytics API
  name: Stratyfix API
  slug: stratyfix-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://stratyfix.com/security
- group: agent
  href: https://artifacts.apis.io/stratyfix-com/llms/stratyfix-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stratyfix-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/stratyfix-com/well-known/stratyfix-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stratyfix-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/stratyfix-com/hosts/stratyfix-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stratyfix-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stratyfix-com/vendors/stratyfix-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stratyfix-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stratyfix.com/terms
- group: auth
  title: ''
  type: Security
  url: https://stratyfix.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stratyfix.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.stratyfix.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://app.stratyfix.com/get-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Stratyfix
- group: auth
  href: https://artifacts.apis.io/stratyfix-com/security/stratyfix-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stratyfix-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stratyfix-com/security/stratyfix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stratyfix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stratyfix.com/
coverage:
  checked: '2026-11-26'
  detail: Get started page renders a large HTML form with no machine‑readable OpenAPI spec discovered
  evidence:
  - status: 200
    url: https://app.stratyfix.com/get-started
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Stratyfix provides revenue performance analytics for B2B SaaS teams, connecting sales, people and finance data so RevOps and revenue leaders can explain performance, identify drivers, and agree on actions with clear ownership. The platform offers dashboards, metrics, and insights to help businesses understand what happened and what to change.
image: https://stratyfix.com/og-image.jpg
layout: provider
modified: '2026-11-25'
name: Stratyfix
nav: Providers
network: true
overview: 'Stratyfix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Revenue, Analytics, Software-as-a-Service, Revenue Operations, and B2B.


  Stratyfix''s developer surface includes getting-started guide and 13 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 18.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 20.4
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
- kind: domain-security
  name: Stratyfix Domain Security
  slug: stratyfix-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Stratyfix Trust Center
  slug: stratyfix-com-trust-center
  summary_line: SOC 2
slug: stratyfix-com
tags:
- Revenue
- Analytics
- Software-as-a-Service
- Revenue Operations
- B2B
website: https://stratyfix.com/
---
