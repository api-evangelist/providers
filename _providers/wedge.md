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
  title: ''
  type: StatusPage
  url: https://wedge.betteruptime.com/
- group: design
  href: https://artifacts.apis.io/wedge/lifecycle/wedge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wedge-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wedge/conformance/wedge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wedge-conformance.yml
- group: other
  href: https://artifacts.apis.io/wedge/hosts/wedge-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wedge-hosts.yml
- group: build
  href: https://artifacts.apis.io/wedge/integrations/wedge-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wedge-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wedge/vendors/wedge-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wedge-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wedge/security/wedge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wedge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wedge.health
- group: company
  title: ''
  type: Blog
  url: https://www.wedge.health/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wedge.health/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wedge.health/terms-of-service
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.wedge.health/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: Wedge Health's own revenue-cycle page says its agents work through a proprietary bridge inside customers' EHRs and payer portals with "No API, no new interface", and wedge.health links no docs, developer portal, llms.txt or contract (api., docs. and developers.wedge.health do not resolve).
  evidence:
  - status: 200
    url: https://www.wedge.health/revenue-cycle-management
  - status: 404
    url: https://www.wedge.health/llms.txt
  - status: 200
    url: https://www.wedge.health/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Wedge Health (Supermodel AI, Inc., Y Combinator S25) builds AI agents for healthcare operations: Medicaid and Medi-Cal enrollment and redetermination (the Gaia platform), autonomous referral management, autonomous front office (calls, scheduling, intake), care gap closure and revenue cycle management, plus co-developed custom workflows. Its agents work inside a customer''s existing EHR (including Epic), payer portals and phone lines; the company states it offers no public API of its own and publishes no developer documentation.'
image: https://cdn.prod.website-files.com/6af498b19816259a1cf3d7b4/6af498b19816259a1cf3d8f8_OpenGraph.png
layout: provider
modified: '2026-12-24'
name: Wedge Health
nav: Providers
network: true
overview: 'Wedge Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, AI Agents, and Revenue Cycle Management.


  Wedge Health''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 12.1
      score: 13.7
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 14.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wedge Health Domain Security
  slug: wedge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wedge
tags:
- Company
- Healthcare
- Artificial Intelligence
- AI Agents
- Revenue Cycle Management
- Medicaid
- Patient Access
website: https://www.wedge.health
---
