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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for managing Solutions, Tables, Records, and Fields in the SmartSuite work management platform. Authentication uses an API Token passed in the Authorization header with the Workspace ID in th
  name: SmartSuite REST API
  slug: rest-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/smartsuite/security/smartsuite-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/smartsuite-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/smartsuite/security/smartsuite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smartsuite-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hellosmartsuite
- group: company
  title: ''
  type: Website
  url: https://www.smartsuite.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.smartsuite.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smartsuite.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.smartsuite.com/signup
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.smartsuite.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.smartsuite.com/blog
- group: other
  href: https://artifacts.apis.io/smartsuite/compliance/smartsuite-compliance.yml
  title: ''
  type: Attestations
  url: compliance/smartsuite-compliance.yml
created: '2026-05-11'
description: SmartSuite is a collaborative work management platform that helps teams plan, track, and manage workflows, projects, and everyday tasks using customizable solutions, tables, records, and automations. The platform combines spreadsheet, database, project management, and workflow automation capabilities into a unified workspace. SmartSuite's REST API provides programmatic access to Solutions, Tables, Records, and Fields using token-based authentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smartsuite.png
layout: provider
modified: '2026-05-11'
name: SmartSuite
nav: Providers
network: true
overview: 'SmartSuite is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Work Management, Project Management, Collaboration, Workflow Automation, and No-Code.


  SmartSuite''s developer surface includes documentation, pricing, signup flow, engineering blog, and 6 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smartsuite/smartsuite-2026-06-20T194048.png
security:
- kind: domain-security
  name: SmartSuite Domain Security
  slug: smartsuite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SmartSuite Trust Center
  slug: smartsuite-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
slug: smartsuite
tags:
- Work Management
- Project Management
- Collaboration
- Workflow Automation
- No-Code
- Productivity
website: https://www.smartsuite.com
---
