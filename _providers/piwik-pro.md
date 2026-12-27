---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 94
  human_in_the_loop: 5
  name: Piwik PRO Agentic Access
  operation_count: 204
  slug: piwik-pro-agentic-access
  summary_line: 204 operations · 94 acting · 5 human-in-the-loop
api_count: 1
apis:
- description: Piwik PRO provides a Web API for analytics, access control, and data activation as documented in the developer portal.
  name: Piwik PRO Web API
  slug: piwik-pro-web-api
- baseURL: https://{account}.piwik.pro
  baseurl_source: declared
  description: The Access Control API from Piwik PRO — 15 operation(s) for access control.
  name: Piwik PRO Access Control API
  slug: piwik-pro-access-control-api
- baseURL: https://{account}.piwik.pro
  baseurl_source: declared
  description: The Analytics API from Piwik PRO — 15 operation(s) for analytics.
  name: Piwik PRO Analytics API
  slug: piwik-pro-analytics-api
- baseURL: https://{account}.piwik.pro
  baseurl_source: declared
  description: The Apps API from Piwik PRO — 4 operation(s) for apps.
  name: Piwik PRO Apps API
  slug: piwik-pro-apps-api
- baseURL: https://{account}.piwik.pro
  baseurl_source: declared
  description: The Audit Log API from Piwik PRO — 1 operation(s) for audit log.
  name: Piwik PRO Audit Log API
  slug: piwik-pro-audit-log-api
- baseURL: https://{account}.piwik.pro
  baseurl_source: declared
  description: The Container Settings API from Piwik PRO — 7 operation(s) for container settings.
  name: Piwik PRO Container Settings API
  slug: piwik-pro-container-settings-api
- baseURL: https://{account}.piwik.pro
  baseurl_source: declared
  description: The Data Activation API from Piwik PRO — 35 operation(s) for data activation.
  name: Piwik PRO Data Activation API
  slug: piwik-pro-data-activation-api
- baseURL: https://{account}.piwik.pro
  baseurl_source: declared
  description: The Meta sites API from Piwik PRO — 7 operation(s) for meta sites.
  name: Piwik PRO Meta sites API
  slug: piwik-pro-meta-sites-api
- baseURL: https://{account}.piwik.pro
  baseurl_source: declared
  description: The Modules API from Piwik PRO — 4 operation(s) for modules.
  name: Piwik PRO Modules API
  slug: piwik-pro-modules-api
- baseURL: https://{account}.piwik.pro
  baseurl_source: declared
  description: The OAuth API from Piwik PRO — 1 operation(s) for oauth.
  name: Piwik PRO OAuth API
  slug: piwik-pro-oauth-api
- baseURL: https://{account}.piwik.pro
  baseurl_source: declared
  description: The Tag Manager API from Piwik PRO — 36 operation(s) for tag manager.
  name: Piwik PRO Tag Manager API
  slug: piwik-pro-tag-manager-api
- baseURL: https://{account}.piwik.pro
  baseurl_source: declared
  description: The Tracker API from Piwik PRO — 3 operation(s) for tracker.
  name: Piwik PRO Tracker API
  slug: piwik-pro-tracker-api
- baseURL: https://{account}.piwik.pro
  baseurl_source: declared
  description: The Tracker Settings API from Piwik PRO — 5 operation(s) for tracker settings.
  name: Piwik PRO Tracker Settings API
  slug: piwik-pro-tracker-settings-api
- baseURL: https://{account}.piwik.pro
  baseurl_source: declared
  description: The User Groups API from Piwik PRO — 6 operation(s) for user groups.
  name: Piwik PRO User Groups API
  slug: piwik-pro-user-groups-api
- baseURL: https://{account}.piwik.pro
  baseurl_source: declared
  description: The Users API from Piwik PRO — 7 operation(s) for users.
  name: Piwik PRO Users API
  slug: piwik-pro-users-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/piwik-pro/capabilities/piwik-pro-capability-edges.yml
  title: Piwik PRO Business Capability Map
  type: CapabilityMap
  url: capabilities/piwik-pro-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/piwik-pro/vendors/piwik-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/piwik-pro-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developers.piwik.pro/
- group: agent
  href: https://artifacts.apis.io/piwik-pro/agentic-access/piwik-pro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/piwik-pro-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/piwik-pro/rate-limits/piwik-pro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/piwik-pro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/piwik-pro/plans/piwik-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/piwik-pro-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/piwik-pro/rules/piwik-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/piwik-pro-rules.yml
- group: design
  href: https://artifacts.apis.io/piwik-pro/vocabulary/piwik-pro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/piwik-pro-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/piwik-pro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/piwik-pro/authentication/piwik-pro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/piwik-pro-authentication.yml
- group: design
  href: https://artifacts.apis.io/piwik-pro/errors/piwik-pro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/piwik-pro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/piwik-pro/conformance/piwik-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/piwik-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/piwik-pro/llms/piwik-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/piwik-pro-llms.txt
- group: auth
  href: https://artifacts.apis.io/piwik-pro/well-known/piwik-pro-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/piwik-pro-support-security.txt
- group: agent
  href: https://artifacts.apis.io/piwik-pro/well-known/piwik-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/piwik-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/piwik-pro/hosts/piwik-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/piwik-pro-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.piwik.pro/
- group: company
  title: ''
  type: Newsroom
  url: https://piwik.pro/media/
- group: start
  title: ''
  type: Login
  url: https://piwik.pro/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PiwikPRO/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.piwik.pro/docs/browser-js-api
- group: auth
  href: https://artifacts.apis.io/piwik-pro/security/piwik-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/piwik-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://piwik.pro/
- group: commercial
  title: ''
  type: Pricing
  url: https://piwik.pro/pricing/
- group: company
  title: ''
  type: Blog
  url: https://piwik.pro/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://piwik.pro/privacy/
created: '2026-11-16'
description: Piwik PRO provides a privacy‑first analytics, tag management and data activation platform designed for enterprises that need full control over data collection, storage and reporting. It supports compliance frameworks such as GDPR, HIPAA and CCPA, offers on‑premises and cloud deployments, and includes features like heatmaps, session replay, funnel analysis, and integrations with major marketing tools. The platform emphasizes data ownership, allowing customers to host data within their own infrastructure or in secure cloud environments while maintaining detailed consent management and audit capabilities.
image: https://piwik.pro/wp-content/uploads/2024/08/1200x628-Home-Page-Element-yoast-1024x536-1.png
layout: provider
modified: '2026-11-16'
name: Piwik PRO
nav: Providers
network: true
overview: 'Piwik PRO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Access Control API, Analytics API, Apps API, and 12 more. Tagged areas include Analytics, Privacy, Data Activation, Enterprise, and Compliance.


  The Piwik PRO catalog on APIs.io includes 1 Spectral governance ruleset.


  Piwik PRO''s developer surface includes documentation, authentication, support, getting-started guide, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: Piwik PRO Plans Pricing
  plan_count: 2
  slug: piwik-pro-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 3
  name: Piwik PRO Rate Limits
  slug: piwik-pro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Piwik PRO API Rules
  rule_count: 42
  severity_counts:
    error: 30
    hint: 0
    info: 5
    warn: 7
  slug: piwik-pro-rules
scopes:
- name: Piwik PRO Scopes
  scope_count: 0
  slug: piwik-pro-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 49.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.96
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 64.2
    developer_ergonomics: 30.8
    discoverability: 85.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Piwik PRO Authentication
  slug: piwik-pro-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Piwik PRO Domain Security
  slug: piwik-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: piwik-pro-create-and-invite-user
  slug: piwik-pro-create-and-invite-user
  url: https://artifacts.apis.io/piwik-pro/skills/piwik-pro-create-and-invite-user.md
- name: piwik-pro-data-activation-create-and-activate
  slug: piwik-pro-data-activation-create-and-activate
  url: https://artifacts.apis.io/piwik-pro/skills/piwik-pro-data-activation-create-and-activate.md
- name: piwik-pro-modules-get-user-access
  slug: piwik-pro-modules-get-user-access
  url: https://artifacts.apis.io/piwik-pro/skills/piwik-pro-modules-get-user-access.md
- name: piwik-pro-set-app-permission-for-user
  slug: piwik-pro-set-app-permission-for-user
  url: https://artifacts.apis.io/piwik-pro/skills/piwik-pro-set-app-permission-for-user.md
slug: piwik-pro
tags:
- Analytics
- Privacy
- Data Activation
- Enterprise
- Compliance
website: https://piwik.pro/
---
