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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    mcp_server: verified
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
  score: 29.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'JSON:API compliant REST API for managing candidates, jobs, applications, users, departments, and recruitment workflows in Teamtailor. Available in EU (api.teamtailor.com), NA (api.na.teamtailor.com), '
  name: Teamtailor API
  slug: rest-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/teamtailor/security/teamtailor-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/teamtailor-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/teamtailor/security/teamtailor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teamtailor-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Teamtailor
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/teamtailor
- group: company
  title: ''
  type: Website
  url: https://www.teamtailor.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.teamtailor.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.teamtailor.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://app.teamtailor.com/users/sign_up
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/teamtailor/partner-integration-skill
created: '2026-05-11'
description: Teamtailor is an applicant tracking system (ATS) and employer branding platform that helps companies attract, engage, and hire candidates with customizable career sites, recruitment workflows, candidate communications, and analytics. The platform supports collaborative hiring, GDPR compliance, and a marketplace of integrations. Teamtailor's API follows the JSON:API specification with regional base URLs and uses token-based authentication with Public, Internal, and Admin key permission levels.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/teamtailor.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.teamtailor.com over HTTP.
  name: Teamtailor MCP Server
  slug: teamtailor
modified: '2026-05-11'
name: Teamtailor
nav: Providers
network: true
overview: 'Teamtailor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Applicant Tracking, Recruiting, Human Resources, Hiring, and Employer Branding.


  Teamtailor''s developer surface includes documentation, pricing, signup flow, and 6 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 18.8
      score: 8.0
      weight: 0.15
    base: 16.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.72
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 14.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/teamtailor/teamtailor-2026-06-20T194958.png
security:
- kind: domain-security
  name: Teamtailor Domain Security
  slug: teamtailor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Teamtailor Trust Center
  slug: teamtailor-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: teamtailor
tags:
- Applicant Tracking
- Recruiting
- Human Resources
- Hiring
- Employer Branding
website: https://www.teamtailor.com
---
