---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Caspio Agentic Access
  operation_count: 22
  slug: caspio-agentic-access
  summary_line: 22 operations · 10 acting
api_count: 1
apis:
- description: REST API for Caspio Bridge accounts providing programmatic access to tables, views, records, files, users, applications, and tasks. Uses OAuth 2.0 client credentials flow to obtain Bearer access token
  name: Caspio REST API
  slug: rest-api
- baseURL: https://{account}.caspio.com/rest/v3
  baseurl_source: declared
  description: Caspio applications
  name: Caspio Applications API
  slug: caspio-applications-api
- baseURL: https://{account}.caspio.com/rest/v3
  baseurl_source: declared
  description: OAuth 2.0 token endpoint
  name: Caspio Authentication API
  slug: caspio-authentication-api
- baseURL: https://{account}.caspio.com/rest/v3
  baseurl_source: declared
  description: File management
  name: Caspio Files API
  slug: caspio-files-api
- baseURL: https://{account}.caspio.com/rest/v3
  baseurl_source: declared
  description: Table schema and record operations
  name: Caspio Tables API
  slug: caspio-tables-api
- baseURL: https://{account}.caspio.com/rest/v3
  baseurl_source: declared
  description: Scheduled tasks
  name: Caspio Tasks API
  slug: caspio-tasks-api
- baseURL: https://{account}.caspio.com/rest/v3
  baseurl_source: declared
  description: Application user management
  name: Caspio Users API
  slug: caspio-users-api
- baseURL: https://{account}.caspio.com/rest/v3
  baseurl_source: declared
  description: View record operations
  name: Caspio Views API
  slug: caspio-views-api
artifact_total: 22
collections:
- collection_type: open
  name: Caspio REST Applications API
  slug: open-caspio-applications-api
- collection_type: open
  name: Caspio REST Applications Authentication API
  slug: open-caspio-authentication-api
- collection_type: open
  name: Caspio REST Applications Files API
  slug: open-caspio-files-api
- collection_type: open
  name: Caspio REST Applications Tables API
  slug: open-caspio-tables-api
- collection_type: open
  name: Caspio REST Applications Tasks API
  slug: open-caspio-tasks-api
- collection_type: open
  name: Caspio REST Applications Users API
  slug: open-caspio-users-api
- collection_type: open
  name: Caspio REST Applications Views API
  slug: open-caspio-views-api
- collection_type: open
  name: Caspio REST API
  slug: open-caspio
common:
- group: other
  href: https://artifacts.apis.io/caspio/capabilities/caspio-capability-edges.yml
  title: Caspio Business Capability Map
  type: CapabilityMap
  url: capabilities/caspio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/caspio/agentic-access/caspio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/caspio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/caspio/security/caspio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/caspio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/caspio/security/caspio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caspio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/caspio/authentication/caspio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/caspio-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.caspio.com/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/caspio-inc
- group: company
  title: ''
  type: Website
  url: https://www.caspio.com
- group: docs
  title: ''
  type: Documentation
  url: https://howto.caspio.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.caspio.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://pages.caspio.com/free-trial
- group: operate
  title: ''
  type: Support
  url: https://www.caspio.com/support/
- group: other
  href: https://artifacts.apis.io/caspio/compliance/caspio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/caspio-compliance.yml
created: '2026-05-11'
description: Caspio is a low-code cloud platform for building online database applications without writing code, enabling business users and developers to create multi-user data-driven web apps through a point-and-click visual builder. The platform includes automated workflows, AI integration, identity management, and compliance tooling, and exposes a REST API for managing tables, views, records, files, users, and tasks in a Caspio account.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/caspio.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.caspio.com over HTTP.
  name: Caspio MCP Server
  slug: caspio
modified: '2026-05-11'
name: Caspio
nav: Providers
network: true
overview: 'Caspio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Applications API, Authentication API, Files API, and 5 more. Tagged areas include Low-Code, No-Code, Database, Application Platform, and Cloud Database.


  The Caspio catalog on APIs.io includes 1 Spectral governance ruleset.


  Caspio''s developer surface includes authentication, engineering blog, documentation, pricing, signup flow, support, and 7 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Caspio API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 1
  slug: caspio-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.06
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 55.4
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 36.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/caspio/caspio-2026-06-20T174035.png
security:
- kind: authentication
  name: Caspio Authentication
  slug: caspio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Caspio Domain Security
  slug: caspio-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Caspio Trust Center
  slug: caspio-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA, GDPR, FIPS 140
slug: caspio
tags:
- Low-Code
- No-Code
- Database
- Application Platform
- Cloud Database
- Online Forms
- Workflow Automation
website: https://www.caspio.com
---
