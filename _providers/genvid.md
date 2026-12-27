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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Genvid provides a boundary tool contract with 27 supported tools for AI production platform.
  name: Genvid API
  slug: genvid-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/genvid/llms/genvid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genvid-llms.txt
- group: agent
  href: https://artifacts.apis.io/genvid/well-known/genvid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genvid-well-known.yml
- group: other
  href: https://artifacts.apis.io/genvid/hosts/genvid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genvid-hosts.yml
- group: other
  href: https://artifacts.apis.io/genvid/vendors/genvid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genvid-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://genvid.com/trust/what-we-sign
- group: company
  title: ''
  type: Newsroom
  url: https://genvid.com/news/
- group: auth
  href: https://artifacts.apis.io/genvid/security/genvid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genvid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genvid.com
- group: docs
  title: ''
  type: Documentation
  url: https://genvid.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.genvid.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genvid.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genvid.com/terms-of-use/
coverage:
  checked: '2026-12-02'
  detail: Documentation at https://genvid.com/docs is a JavaScript-rendered page with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://genvid.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Genvid provides a studio‑grade AI production platform that enables creators in TV, film, and games to generate, govern, and lineage AI‑generated assets. The platform offers a unified system of record, open MCP and API integration, and tools for asset management, production management, and provenance tracking, helping studios maintain control and compliance over AI‑generated content.
image: https://genvid.com/wp-content/uploads/2026/02/seo.png
layout: provider
modified: '2026-12-02'
name: Genvid
nav: Providers
network: true
overview: 'Genvid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Production, Media Production, Content Governance, budget management, and Asset Management.


  Genvid''s developer surface includes documentation and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 13.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.19
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genvid/genvid-2026-12-08T211741.png
security:
- kind: domain-security
  name: Genvid Domain Security
  slug: genvid-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: genvid
tags:
- AI Production
- Media Production
- Content Governance
- budget management
- Asset Management
- Tool Integration
- Compliance
website: https://genvid.com
---
