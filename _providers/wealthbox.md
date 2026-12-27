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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Wealthbox Agentic Access
  operation_count: 24
  slug: wealthbox-agentic-access
  summary_line: 24 operations · 11 acting
api_count: 1
apis:
- description: REST API for managing contacts, tasks, events, opportunities, projects, notes, workflows, custom fields, teams, and activity streams in Wealthbox CRM. Supports personal Access Tokens (ACCESS_TOKEN hea
  name: Wealthbox CRM API
  slug: crm-api
- baseURL: https://api.crmworkspace.com
  baseurl_source: declared
  description: The Activity API from Wealthbox — 1 operation(s) for activity.
  name: Wealthbox Activity API
  slug: wealthbox-activity-api
- baseURL: https://api.crmworkspace.com
  baseurl_source: declared
  description: The Contacts API from Wealthbox — 2 operation(s) for contacts.
  name: Wealthbox Contacts API
  slug: wealthbox-contacts-api
- baseURL: https://api.crmworkspace.com
  baseurl_source: declared
  description: The Events API from Wealthbox — 1 operation(s) for events.
  name: Wealthbox Events API
  slug: wealthbox-events-api
- baseURL: https://api.crmworkspace.com
  baseurl_source: declared
  description: The Notes API from Wealthbox — 1 operation(s) for notes.
  name: Wealthbox Notes API
  slug: wealthbox-notes-api
- baseURL: https://api.crmworkspace.com
  baseurl_source: declared
  description: The Opportunities API from Wealthbox — 1 operation(s) for opportunities.
  name: Wealthbox Opportunities API
  slug: wealthbox-opportunities-api
- baseURL: https://api.crmworkspace.com
  baseurl_source: declared
  description: The Profile API from Wealthbox — 1 operation(s) for profile.
  name: Wealthbox Profile API
  slug: wealthbox-profile-api
- baseURL: https://api.crmworkspace.com
  baseurl_source: declared
  description: The Tasks API from Wealthbox — 2 operation(s) for tasks.
  name: Wealthbox Tasks API
  slug: wealthbox-tasks-api
- baseURL: https://api.crmworkspace.com
  baseurl_source: declared
  description: The Teams API from Wealthbox — 1 operation(s) for teams.
  name: Wealthbox Teams API
  slug: wealthbox-teams-api
- baseURL: https://api.crmworkspace.com
  baseurl_source: declared
  description: The Users API from Wealthbox — 1 operation(s) for users.
  name: Wealthbox Users API
  slug: wealthbox-users-api
- baseURL: https://api.crmworkspace.com
  baseurl_source: declared
  description: The Workflows API from Wealthbox — 2 operation(s) for workflows.
  name: Wealthbox Workflows API
  slug: wealthbox-workflows-api
artifact_total: 29
collections:
- collection_type: open
  name: Wealthbox CRM Activity API
  slug: open-wealthbox-activity-api
- collection_type: open
  name: Wealthbox CRM Activity Contacts API
  slug: open-wealthbox-contacts-api
- collection_type: open
  name: Wealthbox CRM Activity Events API
  slug: open-wealthbox-events-api
- collection_type: open
  name: Wealthbox CRM Activity Notes API
  slug: open-wealthbox-notes-api
- collection_type: open
  name: Wealthbox CRM Activity Opportunities API
  slug: open-wealthbox-opportunities-api
- collection_type: open
  name: Wealthbox CRM Activity Profile API
  slug: open-wealthbox-profile-api
- collection_type: open
  name: Wealthbox CRM Activity Tasks API
  slug: open-wealthbox-tasks-api
- collection_type: open
  name: Wealthbox CRM Activity Teams API
  slug: open-wealthbox-teams-api
- collection_type: open
  name: Wealthbox CRM Activity Users API
  slug: open-wealthbox-users-api
- collection_type: open
  name: Wealthbox CRM Activity Workflows API
  slug: open-wealthbox-workflows-api
- collection_type: open
  name: Wealthbox CRM API
  slug: open-wealthbox
common:
- group: other
  href: https://artifacts.apis.io/wealthbox/capabilities/wealthbox-capability-edges.yml
  title: Wealthbox Business Capability Map
  type: CapabilityMap
  url: capabilities/wealthbox-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wealthbox/agentic-access/wealthbox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wealthbox-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wealthbox/security/wealthbox-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wealthbox-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wealthbox/security/wealthbox-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wealthbox-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wealthbox/security/wealthbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wealthbox-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wealthbox/authentication/wealthbox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wealthbox-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wealthbox/scopes/wealthbox-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wealthbox-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/starburstlabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wealthboxcrm
- group: company
  title: ''
  type: Website
  url: https://www.wealthbox.com
- group: docs
  title: ''
  type: Documentation
  url: https://dev.wealthbox.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wealthbox.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.crmworkspace.com/signup
- group: company
  title: ''
  type: Blog
  url: https://www.wealthbox.com/blog/feed/
created: '2026-05-11'
description: Wealthbox is a CRM platform built specifically for financial advisors, offering contact management, task workflows, opportunities, projects, and collaborative team features tailored to wealth management practices. The platform's REST API supports both personal Access Tokens and OAuth 2.0 for integrations, exposing CRUD endpoints for contacts, tasks, events, notes, workflows, custom fields, and activity streams under the api.crmworkspace.com base URL.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wealthbox.png
layout: provider
modified: '2026-05-11'
name: Wealthbox
nav: Providers
network: true
overview: 'Wealthbox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Activity API, Contacts API, Events API, and 8 more. Tagged areas include CRM, Financial Advisors, Wealth Management, Contact Management, and Workflow Automation.


  The Wealthbox catalog on APIs.io includes 1 Spectral governance ruleset.


  Wealthbox''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, and 9 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Wealthbox API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: wealthbox-rules
scopes:
- name: Wealthbox Scopes
  scope_count: 2
  slug: wealthbox-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.38
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 17.4
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 34.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wealthbox/wealthbox-2026-06-20T201306.png
security:
- kind: authentication
  name: Wealthbox Authentication
  slug: wealthbox-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Wealthbox Domain Security
  slug: wealthbox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wealthbox Vulnerability Disclosure
  slug: wealthbox-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Wealthbox Trust Center
  slug: wealthbox-trust-center
  summary_line: SOC 2, GDPR
slug: wealthbox
tags:
- CRM
- Financial Advisors
- Wealth Management
- Contact Management
- Workflow Automation
- Software-as-a-Service
website: https://www.wealthbox.com
---
