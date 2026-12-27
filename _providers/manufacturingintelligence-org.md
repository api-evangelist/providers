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
- group: other
  href: https://artifacts.apis.io/manufacturingintelligence-org/hosts/manufacturingintelligence-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/manufacturingintelligence-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/manufacturingintelligence-org/vendors/manufacturingintelligence-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/manufacturingintelligence-org-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heraengineering.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.heraengineering.com/blog/
- group: auth
  href: https://artifacts.apis.io/manufacturingintelligence-org/security/manufacturingintelligence-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manufacturingintelligence-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.manufacturingintelligence.org
coverage:
  checked: '2026-12-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered hosts.
  evidence:
  - status: 0
    url: https://api.manufacturingintelligence.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: HERA (formerly Manufacturing Intelligence) provides engineering teams with software tools that automate drawing checks, document drafting, and revision review. Backed by Y Combinator, the platform offers products such as Review Software, Auto‑drafting, and P&ID Agent to streamline busywork in manufacturing, construction, and robotics. The company aims to help manufacturers carry engineering requirements through to finished parts, reducing manual effort and improving compliance.
image: https://www.heraengineering.com/social/hera-engineering.jpg
layout: provider
modified: '2026-12-21'
name: HERA
nav: Providers
network: true
overview: 'HERA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Engineering, Manufacturing, Software, and Automation.


  HERA''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.77
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: HERA Domain Security
  slug: manufacturingintelligence-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: manufacturingintelligence-org
tags:
- Company
- Engineering
- Manufacturing
- Software
- Automation
website: https://www.manufacturingintelligence.org
---
