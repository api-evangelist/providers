---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for building custom compliance, evidence, and risk workflows on Sprinto. Detailed reference is gated; access is provisioned through Sprinto support.
  name: Sprinto Platform API
  slug: platform-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/sprinto/security/sprinto-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sprinto-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sprinto/security/sprinto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sprinto-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://sprinto.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goSprinto
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sprinto-com
- group: company
  title: ''
  type: Website
  url: https://sprinto.com/
- group: other
  title: ''
  type: Developer
  url: https://www.sprinto.com/api/
- group: commercial
  href: https://artifacts.apis.io/sprinto/plans/sprinto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sprinto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sprinto/rate-limits/sprinto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sprinto-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sprinto/finops/sprinto-finops.yml
  title: ''
  type: FinOps
  url: finops/sprinto-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://sprinto.com/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.sprinto.com/llms.txt
- group: other
  href: https://artifacts.apis.io/sprinto/compliance/sprinto-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sprinto-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gosprinto/compliance-skills
created: '2026-05-08'
description: Sprinto is a security and compliance automation platform supporting SOC 2, ISO 27001, HIPAA, GDPR, PCI DSS, and more. Sprinto offers an API for building custom compliance and risk workflows; specific public reference docs are limited and require a customer login.
finops:
- has_sources: true
  method: generated
  name: Sprinto Finops
  primary_unit: ''
  service_category: Compliance & Governance
  slug: sprinto-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sprinto.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.sprinto.com over HTTP; 4 tools listed.
  name: Sprinto MCP Server
  slug: sprinto
- description: Remote MCP server at developer.sprinto.com over HTTP.
  name: Sprinto MCP Server
  slug: sprinto-2
modified: '2026-05-08'
name: Sprinto
nav: Providers
network: true
overview: 'Sprinto is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GRC, Compliance, SOC 2, ISO 27001, and Security.


  Sprinto''s developer surface includes engineering blog and 13 more developer resources.'
plans:
- name: Sprinto Plans Pricing
  plan_count: 1
  slug: sprinto-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: Sprinto Rate Limits
  slug: sprinto-rate-limits
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 14.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.4
  coverage:
    artifact_dirs: 13
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 66.7
    operational_transparency: 9.5
  previous_composite: 13.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sprinto/sprinto-2026-06-20T194423.png
security:
- kind: domain-security
  name: Sprinto Domain Security
  slug: sprinto-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Sprinto Trust Center
  slug: sprinto-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: sprinto
tags:
- GRC
- Compliance
- SOC 2
- ISO 27001
- Security
- Risk Management
website: https://sprinto.com/
---
