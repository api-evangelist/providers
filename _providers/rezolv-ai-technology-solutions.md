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
  href: https://artifacts.apis.io/rezolv-ai-technology-solutions/hosts/rezolv-ai-technology-solutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rezolv-ai-technology-solutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/rezolv-ai-technology-solutions/vendors/rezolv-ai-technology-solutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rezolv-ai-technology-solutions-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rezolv.com/legal-notice-case-management
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rezolv.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/rezolv-ai-technology-solutions/security/rezolv-ai-technology-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rezolv-ai-technology-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rezolv.com
coverage:
  checked: '2026-12-14'
  detail: No public API contract discovered; attempts to fetch OpenAPI spec at https://api.rezolv.com/openapi.json returned no response.
  evidence:
  - status: 0
    url: https://api.rezolv.com/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-14'
description: Rezolv AI Technology Solutions provides an AI-driven platform for lending and debt collection, offering voice agents in multiple Indian languages, digital communication channels, field app management, automated allocation strategies, and comprehensive dashboards for banks and lenders. The platform integrates case management, smart payments, compliance tools, and data privacy features to improve recovery rates and customer experience.
image: https://cdn.prod.website-files.com/6713e1c8bff236c60cb2e5dd/671404249ba04f04d71d1893_Open%20Graph.jpg
layout: provider
modified: '2026-12-14'
name: Rezolv Ai Technology Solutions
nav: Providers
network: true
overview: Rezolv Ai Technology Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Lending, Debt Collection, and Platform.
random_paper: 23
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.38
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rezolv Ai Technology Solutions Domain Security
  slug: rezolv-ai-technology-solutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rezolv-ai-technology-solutions
tags:
- Company
- Artificial Intelligence
- Lending
- Debt Collection
- Platform
website: https://rezolv.com
---
