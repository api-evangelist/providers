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
- group: agent
  href: https://artifacts.apis.io/dla-piper/well-known/dla-piper-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dla-piper-well-known.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.dlapiper.com/
- group: other
  href: https://artifacts.apis.io/dla-piper/hosts/dla-piper-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dla-piper-hosts.yml
- group: other
  href: https://artifacts.apis.io/dla-piper/vendors/dla-piper-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dla-piper-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dla-piper/security/dla-piper-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dla-piper-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dla-piper/security/dla-piper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dla-piper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dlapiper.com/
coverage:
  checked: '2026-11-24'
  detail: DLA Piper is a law firm whose hosts (dlapiper.com, intelligence.dlapiper.com, a2a.dlapiper.com AI-law hub, paymentportal) serve marketing and insight pages only; contract discovery on api.dlapiper.com and all sibling hosts found no OpenAPI, GraphQL, MCP or agent card.
  evidence:
  - status: 200
    url: https://dlapiper.com/
  - status: 200
    url: https://a2a.dlapiper.com/
  - status: 200
    url: https://intelligence.dlapiper.com/
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: DLA Piper is a global law firm with lawyers across the Americas, Europe, the Middle East, Africa and Asia Pacific, advising clients on corporate, litigation, regulatory, intellectual property, technology and AI law. It runs sites such as DLA Piper Intelligence (intelligence.dlapiper.com) and its Algorithm to Advantage AI law hub (a2a.dlapiper.com), but publishes no public developer program, API documentation or machine-readable API contract.
image: https://edge.sitecorecloud.io/dlapiperukl2c48-dlapiper7aff-prodb8eb-83a9/media/project/dlapiper-tenant/dlapiper/brand-images/dla-piper-og-image-default-logo.jpg?w=1200&h=630&iar=1
layout: provider
modified: '2026-11-24'
name: DLA Piper
nav: Providers
network: true
overview: DLA Piper is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Law Firms, Professional Services, and Artificial Intelligence.
random_paper: 14
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.23
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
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
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DLA Piper Domain Security
  slug: dla-piper-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: DLA Piper Trust Center
  slug: dla-piper-trust-center
  summary_line: ISO 27001
slug: dla-piper
tags:
- Company
- Legal
- Law Firms
- Professional Services
- Artificial Intelligence
- Regulatory Compliance
website: https://dlapiper.com/
---
