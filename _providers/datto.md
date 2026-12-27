---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    pagination_ratio: false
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
  score: 26.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://concord-api.centrastage.net/api
  baseurl_source: declared
  description: Operations on accounts
  name: Datto /v2/account API
  slug: datto-v2-account-api
- baseURL: https://concord-api.centrastage.net/api
  baseurl_source: declared
  description: Fetching RMM Activity Logs
  name: Datto /v2/activity-logs API
  slug: datto-v2-activity-logs-api
- baseURL: https://concord-api.centrastage.net/api
  baseurl_source: declared
  description: Operations on alerts
  name: Datto /v2/alert API
  slug: datto-v2-alert-api
- baseURL: https://concord-api.centrastage.net/api
  baseurl_source: declared
  description: Operations on audit data
  name: Datto /v2/audit API
  slug: datto-v2-audit-api
- baseURL: https://concord-api.centrastage.net/api
  baseurl_source: declared
  description: Operations on devices
  name: Datto /v2/device API
  slug: datto-v2-device-api
- baseURL: https://concord-api.centrastage.net/api
  baseurl_source: declared
  description: Operations on filters
  name: Datto /v2/filter API
  slug: datto-v2-filter-api
- baseURL: https://concord-api.centrastage.net/api
  baseurl_source: declared
  description: Operations on jobs
  name: Datto /v2/job API
  slug: datto-v2-job-api
- baseURL: https://concord-api.centrastage.net/api
  baseurl_source: declared
  description: Operations on sites
  name: Datto /v2/site API
  slug: datto-v2-site-api
- baseURL: https://concord-api.centrastage.net/api
  baseurl_source: declared
  conformant_ops: 0
  description: RMM API System operations
  name: Datto /v2/system API
  slug: datto-v2-system-api
- baseURL: https://concord-api.centrastage.net/api
  baseurl_source: declared
  description: Operations on users
  name: Datto /v2/user API
  slug: datto-v2-user-api
artifact_total: 29
collections:
- collection_type: open
  name: Datto RMM /v2/account /v2/account /v2/account API
  slug: open-datto-v2-account-api
- collection_type: open
  name: Datto RMM /v2/account /v2/account /v2/activity-logs API
  slug: open-datto-v2-activity-logs-api
- collection_type: open
  name: Datto RMM /v2/account /v2/account /v2/alert API
  slug: open-datto-v2-alert-api
- collection_type: open
  name: Datto RMM /v2/account /v2/account /v2/audit API
  slug: open-datto-v2-audit-api
- collection_type: open
  name: Datto RMM /v2/account /v2/account /v2/device API
  slug: open-datto-v2-device-api
- collection_type: open
  name: Datto RMM /v2/account /v2/account /v2/filter API
  slug: open-datto-v2-filter-api
- collection_type: open
  name: Datto RMM /v2/account /v2/account /v2/job API
  slug: open-datto-v2-job-api
- collection_type: open
  name: Datto RMM /v2/account /v2/account /v2/site API
  slug: open-datto-v2-site-api
- collection_type: open
  name: Datto RMM /v2/account /v2/account /v2/system API
  slug: open-datto-v2-system-api
- collection_type: open
  name: Datto RMM /v2/account /v2/account /v2/user API
  slug: open-datto-v2-user-api
common:
- group: commercial
  href: https://artifacts.apis.io/datto/plans/datto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datto-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/datto/capabilities/datto-capability-edges.yml
  title: Datto Business Capability Map
  type: CapabilityMap
  url: capabilities/datto-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.datto.com/
- group: other
  href: https://artifacts.apis.io/datto/overlays/datto-rmm-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/datto-rmm-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.datto.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://rmm.datto.com/help/en/Content/2SETUP/APIv2.htm
- group: docs
  title: ''
  type: APIReference
  url: https://concord-api.centrastage.net/api/swagger-ui/index.html
- group: start
  title: ''
  type: SignUp
  url: https://www.datto.com/developers/join
- group: commercial
  title: ''
  type: Pricing
  url: https://www.datto.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.datto.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.datto.com/blog/
- group: build
  title: ''
  type: Integrations
  url: https://www.datto.com/integrations/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kaseya.com/legal/website-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kaseya.com/legal/kaseya-privacy-statement/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.kaseya.com/trust-center/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.datto.com/
- group: auth
  href: https://artifacts.apis.io/datto/authentication/datto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datto-authentication.yml
- group: design
  href: https://artifacts.apis.io/datto/conventions/datto-conventions.yml
  title: ''
  type: Conventions
  url: conventions/datto-conventions.yml
- group: operate
  href: https://artifacts.apis.io/datto/rate-limits/datto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datto-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/datto/errors/datto-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datto-problem-types.yml
- group: design
  href: https://artifacts.apis.io/datto/lifecycle/datto-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/datto-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/datto/lifecycle/datto-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/datto-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/datto/conformance/datto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datto-conformance.yml
- group: agent
  href: https://artifacts.apis.io/datto/mcp/datto-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/datto-mcp.yml
- group: agent
  href: https://artifacts.apis.io/datto/llms/datto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datto-llms.txt
- group: design
  href: https://artifacts.apis.io/datto/data-model/datto-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datto-data-model.yml
- group: start
  href: https://artifacts.apis.io/datto/sandbox/datto-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/datto-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/datto/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/datto/security/datto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datto-domain-security.yml
- group: other
  href: https://artifacts.apis.io/datto/privacy/datto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datto/compliance/datto-compliance.yml
  title: ''
  type: Attestations
  url: compliance/datto-compliance.yml
created: '2026-07-17'
description: Datto is a data-protection and IT-management vendor for managed service providers (MSPs) and internal IT teams, now part of Kaseya. Its platform spans business continuity and disaster recovery (SIRIS, ALTO, Endpoint Backup), SaaS Protection for Microsoft 365 and Google Workspace, Remote Monitoring and Management (Datto RMM), Autotask professional services automation (PSA), networking (Wi-Fi, switches, firewalls, Secure Edge), and cybersecurity (Managed SOC, EDR, antivirus). Datto RMM publishes a versioned REST API (v2, OpenAPI 3.1) with platform-specific regional hosts on the CentraStage infrastructure, OAuth 2.0 access tokens, request-rate limiting, and paginated responses, letting partners programmatically manage sites, devices, alerts, jobs, audits, and account variables. Datto runs a formal Developer Program offering sandbox environments, technical enablement, and an integrations marketplace for vendors building on its solutions.
finops:
- has_sources: true
  method: derived
  name: Datto Finops
  primary_unit: ''
  service_category: ''
  slug: datto-finops
  template: true
image: https://www.datto.com/wp-content/uploads/datto-opengraph.jpg
layout: provider
modified: '2026-07-18'
name: Datto
nav: Providers
network: true
overview: 'Datto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including /v2/account API, /v2/activity-logs API, /v2/alert API, and 7 more. Tagged areas include Company, Data Protection, Backup, Disaster Recovery, and Managed Service Providers.


  The Datto catalog on APIs.io includes 1 Spectral governance ruleset.


  Datto''s developer surface includes documentation, API reference, signup flow, pricing, support, engineering blog, authentication, and 24 more developer resources.'
plans:
- name: Datto Plans Pricing
  plan_count: 0
  slug: datto-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: Datto Rate Limits
  slug: datto-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Datto API Rules
  rule_count: 51
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 9
  slug: datto-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.86
  coverage:
    artifact_dirs: 35
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 45.7
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 47.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/datto/datto-2026-07-25T211420.png
security:
- kind: authentication
  name: Datto Authentication
  slug: datto-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Datto Domain Security
  slug: datto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Datto RMM alert triage
  slug: datto-alert-triage
  url: https://artifacts.apis.io/datto/skills/datto-alert-triage.md
- name: Datto RMM device inventory
  slug: datto-device-inventory
  url: https://artifacts.apis.io/datto/skills/datto-device-inventory.md
- name: Datto RMM run a quick job
  slug: datto-run-quick-job
  url: https://artifacts.apis.io/datto/skills/datto-run-quick-job.md
slug: datto
tags:
- Company
- Data Protection
- Backup
- Disaster Recovery
- Managed Service Providers
- RMM
- Endpoint Management
- Cybersecurity
- IT Operations
- SaaS Protection
website: https://www.datto.com/
---
