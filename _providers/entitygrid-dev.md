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
api_count: 1
apis:
- description: EntityGrid provides B2B data and MCP APIs across multiple ecosystems. Documentation is available at the main website.
  name: EntityGrid API
  slug: entitygrid-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://entitygrid.dev/security/
- group: agent
  href: https://artifacts.apis.io/entitygrid-dev/llms/entitygrid-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entitygrid-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/entitygrid-dev/hosts/entitygrid-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/entitygrid-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/entitygrid-dev/vendors/entitygrid-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/entitygrid-dev-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://entitygrid.dev/security
- group: auth
  href: https://artifacts.apis.io/entitygrid-dev/security/entitygrid-dev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/entitygrid-dev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/entitygrid-dev/security/entitygrid-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/entitygrid-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/entitygrid-dev/security/entitygrid-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entitygrid-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entitygrid.dev/
created: '2026-12-24'
description: EntityGrid B2B Email Waterfall MCP provides a B2B email marketing platform that enables businesses to create, manage, and automate email campaigns through a waterfall approach. The service offers robust API access for managing contacts, sending emails, tracking engagement metrics, and integrating with CRM systems. It focuses on delivering high deliverability, detailed analytics, and compliance with email regulations, supporting developers with comprehensive documentation and support resources.
layout: provider
modified: '2026-12-24'
name: EntityGrid B2B Email Waterfall MCP
nav: Providers
network: true
overview: EntityGrid B2B Email Waterfall MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Marketing, B2B, and Automation.
random_paper: 15
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    base: 9.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.3
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EntityGrid B2B Email Waterfall MCP Domain Security
  slug: entitygrid-dev-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: EntityGrid B2B Email Waterfall MCP Vulnerability Disclosure
  slug: entitygrid-dev-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: EntityGrid B2B Email Waterfall MCP Trust Center
  slug: entitygrid-dev-trust-center
  summary_line: PCI DSS, GDPR
slug: entitygrid-dev
tags:
- Company
- Email
- Marketing
- B2B
- Automation
website: https://entitygrid.dev/
---
