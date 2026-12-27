---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: Pylon Agentic Access
  operation_count: 68
  slug: pylon-agentic-access
  summary_line: 68 operations · 38 acting
api_count: 1
apis:
- baseURL: https://api.usepylon.com
  baseurl_source: declared
  description: Customer accounts.
  name: Pylon Accounts API
  slug: pylon-accounts-api
- baseURL: https://api.usepylon.com
  baseurl_source: declared
  description: Individual contacts (end customers).
  name: Pylon Contacts API
  slug: pylon-contacts-api
- baseURL: https://api.usepylon.com
  baseurl_source: declared
  description: Custom field definitions.
  name: Pylon Custom Fields API
  slug: pylon-custom-fields-api
- baseURL: https://api.usepylon.com
  baseurl_source: declared
  description: Support issues (tickets).
  name: Pylon Issues API
  slug: pylon-issues-api
- baseURL: https://api.usepylon.com
  baseurl_source: declared
  description: Knowledge bases, collections, and articles.
  name: Pylon Knowledge Base API
  slug: pylon-knowledge-base-api
- baseURL: https://api.usepylon.com
  baseurl_source: declared
  description: Tags used across issues, accounts, and contacts.
  name: Pylon Tags API
  slug: pylon-tags-api
- baseURL: https://api.usepylon.com
  baseurl_source: declared
  description: Tasks, projects, and milestones.
  name: Pylon Tasks API
  slug: pylon-tasks-api
- baseURL: https://api.usepylon.com
  baseurl_source: declared
  description: Support teams.
  name: Pylon Teams API
  slug: pylon-teams-api
- baseURL: https://api.usepylon.com
  baseurl_source: declared
  description: Internal Pylon users (agents).
  name: Pylon Users API
  slug: pylon-users-api
artifact_total: 27
collections:
- collection_type: open
  name: Pylon Accounts API
  slug: open-pylon-accounts-api
- collection_type: open
  name: Pylon Accounts Contacts API
  slug: open-pylon-contacts-api
- collection_type: open
  name: Pylon Accounts Custom Fields API
  slug: open-pylon-custom-fields-api
- collection_type: open
  name: Pylon Accounts Issues API
  slug: open-pylon-issues-api
- collection_type: open
  name: Pylon Accounts Knowledge Base API
  slug: open-pylon-knowledge-base-api
- collection_type: open
  name: Pylon Accounts Tags API
  slug: open-pylon-tags-api
- collection_type: open
  name: Pylon Accounts Tasks API
  slug: open-pylon-tasks-api
- collection_type: open
  name: Pylon Accounts Teams API
  slug: open-pylon-teams-api
- collection_type: open
  name: Pylon Accounts Users API
  slug: open-pylon-users-api
- collection_type: open
  name: Pylon API
  slug: open-pylon
common:
- group: other
  href: https://artifacts.apis.io/pylon/capabilities/pylon-capability-edges.yml
  title: Pylon Business Capability Map
  type: CapabilityMap
  url: capabilities/pylon-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pylon/agentic-access/pylon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pylon-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pylon/security/pylon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pylon-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pylon/security/pylon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pylon-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pylon/authentication/pylon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pylon-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usepylon
- group: company
  title: ''
  type: Website
  url: https://usepylon.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usepylon.com/pylon-docs/developer/api
- group: commercial
  href: https://artifacts.apis.io/pylon/plans/pylon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pylon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pylon/rate-limits/pylon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pylon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pylon/finops/pylon-finops.yml
  title: ''
  type: FinOps
  url: finops/pylon-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://usepylon.com/blog
created: '2026-06-20'
description: Pylon (usepylon.com) is a B2B customer support and customer operations platform that unifies shared Slack, Microsoft Teams, email, and chat support into a single ticketing system, with a knowledge base, accounts and contacts, AI agents, and a documented public REST API at https://api.usepylon.com.
finops:
- has_sources: true
  method: generated
  name: Pylon Finops
  primary_unit: ''
  service_category: Customer Support and Operations
  slug: pylon-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pylon.png
layout: provider
modified: '2026-06-20'
name: Pylon
nav: Providers
network: true
overview: 'Pylon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Accounts API, Contacts API, Custom Fields API, and 6 more. Tagged areas include Customer Service, Customer Operations, Ticketing, Knowledge Base, and B2B.


  The Pylon catalog on APIs.io includes 1 Spectral governance ruleset.


  Pylon''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Pylon Plans Pricing
  plan_count: 4
  slug: pylon-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: Pylon Rate Limits
  slug: pylon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Pylon API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: pylon-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.87
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 52.4
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 30.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pylon/pylon-2026-06-20T192331.png
security:
- kind: authentication
  name: Pylon Authentication
  slug: pylon-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pylon Domain Security
  slug: pylon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pylon Trust Center
  slug: pylon-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: pylon
tags:
- Customer Service
- Customer Operations
- Ticketing
- Knowledge Base
- B2B
- Help Desk
website: https://usepylon.com/
---
