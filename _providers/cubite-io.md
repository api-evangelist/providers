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
    mcp_server: documented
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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (io.cubite/lms, version 1.0.1 in the official MCP Registry) for running Cubite LMS from Claude or ChatGPT, managing courses, SCORM/xAPI content, learners, certificates and reports; a
  name: Cubite LMS MCP Server
  slug: cubite-lms-mcp
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cubite-io/hosts/cubite-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cubite-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cubite-io/security/cubite-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cubite-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cubite.io/
created: '2026-11-04'
description: Cubite is the company behind Cubite LMS, an AI-powered, multi-tenant learning management system that universities, enterprises and EdTech companies use to launch their own branded learning platform. Each tenant gets its own subdomain or a custom domain, with courses, SCORM/xAPI content, learners, certificates, reports, blogs and analytics, plus AI course generation and an AI tutor. Cubite publishes a remote MCP server (io.cubite/lms, streamable HTTP at https://cubite.io/api/mcp/mcp) in the official MCP Registry so you can run the LMS from Claude or ChatGPT. Cubite also offers Open edX, Moodle and Canvas consulting, customization, migration and hosting.
image: https://cubite.io/cubite-icon-512.png
layout: provider
modified: '2026-11-04'
name: Cubite
nav: Providers
network: true
overview: Cubite is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, LMS, Education, EdTech, and E-Learning.
random_paper: 17
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 8.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.26
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cubite Domain Security
  slug: cubite-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cubite-io
tags:
- Company
- LMS
- Education
- EdTech
- E-Learning
- SCORM
- xAPI
- MCP
- Multi-Tenant
website: https://cubite.io/
---
