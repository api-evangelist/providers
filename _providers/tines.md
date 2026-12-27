---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Tines Agentic Access
  operation_count: 31
  slug: tines-agentic-access
  summary_line: 31 operations · 18 acting
api_count: 1
apis:
- baseURL: https://{tenant-domain}/api/v1
  baseurl_source: declared
  description: Manage individual actions within stories
  name: Tines Actions API
  slug: tines-actions-api
- baseURL: https://{tenant-domain}/api/v1
  baseurl_source: declared
  description: Retrieve audit log entries for tenant activity
  name: Tines Audit Logs API
  slug: tines-audit-logs-api
- baseURL: https://{tenant-domain}/api/v1
  baseurl_source: declared
  description: Manage stored credentials for integrations
  name: Tines Credentials API
  slug: tines-credentials-api
- baseURL: https://{tenant-domain}/api/v1
  baseurl_source: declared
  description: Organize stories, credentials, and resources into folders
  name: Tines Folders API
  slug: tines-folders-api
- baseURL: https://{tenant-domain}/api/v1
  baseurl_source: declared
  description: Manage stories (automated workflows)
  name: Tines Stories API
  slug: tines-stories-api
- baseURL: https://{tenant-domain}/api/v1
  baseurl_source: declared
  description: Manage tags for organizing resources
  name: Tines Tags API
  slug: tines-tags-api
- baseURL: https://{tenant-domain}/api/v1
  baseurl_source: declared
  description: Manage teams and team membership
  name: Tines Teams API
  slug: tines-teams-api
artifact_total: 30
collections:
- collection_type: open
  name: Tines REST Actions API
  slug: open-tines-actions-api
- collection_type: open
  name: Tines REST Actions Audit Logs API
  slug: open-tines-audit-logs-api
- collection_type: open
  name: Tines REST Actions Credentials API
  slug: open-tines-credentials-api
- collection_type: open
  name: Tines REST Actions Folders API
  slug: open-tines-folders-api
- collection_type: open
  name: Tines REST Actions Stories API
  slug: open-tines-stories-api
- collection_type: open
  name: Tines REST Actions Tags API
  slug: open-tines-tags-api
- collection_type: open
  name: Tines REST Actions Teams API
  slug: open-tines-teams-api
common:
- group: agent
  href: https://artifacts.apis.io/tines/agentic-access/tines-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tines-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tines/security/tines-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tines-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tines/security/tines-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tines-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tines/security/tines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tines-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tines/authentication/tines-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tines-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.tines.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tines.com/api/welcome/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/tines
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tines-io
- group: company
  title: ''
  type: Blog
  url: https://www.tines.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tines.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tines.com/
- group: other
  title: ''
  type: X
  url: https://x.com/tines_hq
- group: commercial
  href: https://artifacts.apis.io/tines/plans/tines-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tines-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tines/rate-limits/tines-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tines-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tines/finops/tines-finops.yml
  title: ''
  type: FinOps
  url: finops/tines-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tines/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tines/tines-3b-integrations
created: '2026-06-13'
description: Tines is a no-code intelligent workflow automation platform built for security teams. Its REST API provides programmatic access to manage stories (workflows), actions, agents, credentials, teams, cases, records, folders, dashboards, audit logs, and AI usage. Tenants can also trigger automated workflows via webhooks and integrate with the Tines platform through SCIM for identity provisioning.
examples:
- key_count: 21
  name: Tines Action Example
  slug: tines-action-example
- key_count: 22
  name: Tines Credential Example
  slug: tines-credential-example
- key_count: 17
  name: Tines Story Example
  slug: tines-story-example
finops:
- has_sources: false
  method: generated
  name: Tines Finops
  primary_unit: ''
  service_category: ''
  slug: tines-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tines.png
json_schemas:
- name: Tines Action
  property_count: 21
  slug: tines-action
- name: Tines Credential
  property_count: 20
  slug: tines-credential
- name: Tines Story
  property_count: 17
  slug: tines-story
jsonld:
- class_count: 13
  name: Tines Context
  property_count: 54
  slug: tines-context
layout: provider
modified: '2026-06-13'
name: Tines
nav: Providers
network: true
overview: 'Tines publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Actions API, Audit Logs API, Credentials API, and 4 more. Tagged areas include Security Automation, No-Code, Workflow Automation, Security Operations, and SOAR.


  The Tines catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tines'' developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Tines Plans Pricing
  plan_count: 3
  slug: tines-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Tines Rate Limits
  slug: tines-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tines — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tines-jsonschema-spectral-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.72
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 9.8
    contract_quality: 63.7
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 39.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tines/tines-2026-06-20T195413.png
security:
- kind: authentication
  name: Tines Authentication
  slug: tines-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Tines Domain Security
  slug: tines-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tines Vulnerability Disclosure
  slug: tines-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Tines Trust Center
  slug: tines-trust-center
  summary_line: SOC 2, ISO 27001, GDPR, CSA STAR
slug: tines
tags:
- Security Automation
- No-Code
- Workflow Automation
- Security Operations
- SOAR
- Incident Response
- REST API
- Webhook
website: https://www.tines.com/
---
