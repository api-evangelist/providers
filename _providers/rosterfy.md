---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 94
  human_in_the_loop: 0
  name: Rosterfy Agentic Access
  operation_count: 159
  slug: rosterfy-agentic-access
  summary_line: 159 operations · 94 acting
api_count: 1
apis:
- baseURL: https://{account}.{domain}
  baseurl_source: declared
  description: The Account Module API from Rosterfy, for account module.
  name: Rosterfy Account Module API
  slug: rosterfy-account-module-api
- baseURL: https://{account}.{domain}
  baseurl_source: declared
  description: The Authentication API from Rosterfy, for authentication.
  name: Rosterfy Authentication API
  slug: rosterfy-authentication-api
- baseURL: https://{account}.{domain}
  baseurl_source: declared
  description: The Automatic Rostering API from Rosterfy, for automatic rostering.
  name: Rosterfy Automatic Rostering API
  slug: rosterfy-automatic-rostering-api
- baseURL: https://{account}.{domain}
  baseurl_source: declared
  description: The Blog Module API from Rosterfy, for blog module.
  name: Rosterfy Blog Module API
  slug: rosterfy-blog-module-api
- baseURL: https://{account}.{domain}
  baseurl_source: declared
  description: The Certificate Module API from Rosterfy, for certificate module.
  name: Rosterfy Certificate Module API
  slug: rosterfy-certificate-module-api
- baseURL: https://{account}.{domain}
  baseurl_source: declared
  description: The Event Module API from Rosterfy, for event module.
  name: Rosterfy Event Module API
  slug: rosterfy-event-module-api
- baseURL: https://{account}.{domain}
  baseurl_source: declared
  description: The Form Module API from Rosterfy, for form module.
  name: Rosterfy Form Module API
  slug: rosterfy-form-module-api
- baseURL: https://{account}.{domain}
  baseurl_source: declared
  description: The Headcount Module API from Rosterfy, for headcount module.
  name: Rosterfy Headcount Module API
  slug: rosterfy-headcount-module-api
- baseURL: https://{account}.{domain}
  baseurl_source: declared
  description: The Inventory Module API from Rosterfy, for inventory module.
  name: Rosterfy Inventory Module API
  slug: rosterfy-inventory-module-api
- baseURL: https://{account}.{domain}
  baseurl_source: declared
  description: The Me Module API from Rosterfy, for me module.
  name: Rosterfy Me Module API
  slug: rosterfy-me-module-api
- baseURL: https://{account}.{domain}
  baseurl_source: declared
  description: The Report Module API from Rosterfy, for report module.
  name: Rosterfy Report Module API
  slug: rosterfy-report-module-api
- baseURL: https://{account}.{domain}
  baseurl_source: declared
  description: The Reward Point API from Rosterfy, for reward point.
  name: Rosterfy Reward Point API
  slug: rosterfy-reward-point-api
- baseURL: https://{account}.{domain}
  baseurl_source: declared
  description: The Role Offer Module API from Rosterfy, for role offer module.
  name: Rosterfy Role Offer Module API
  slug: rosterfy-role-offer-module-api
- baseURL: https://{account}.{domain}
  baseurl_source: declared
  description: The Shift Module API from Rosterfy, for shift module.
  name: Rosterfy Shift Module API
  slug: rosterfy-shift-module-api
- baseURL: https://{account}.{domain}
  baseurl_source: declared
  description: The Training Module API from Rosterfy, for training module.
  name: Rosterfy Training Module API
  slug: rosterfy-training-module-api
- baseURL: https://{account}.{domain}
  baseurl_source: declared
  description: The User Module API from Rosterfy, for user module.
  name: Rosterfy User Module API
  slug: rosterfy-user-module-api
- baseURL: https://{account}.{domain}
  baseurl_source: declared
  description: The Utilities API from Rosterfy, for utilities.
  name: Rosterfy Utilities API
  slug: rosterfy-utilities-api
artifact_total: 27
asyncapis:
- description: ''
  name: Rosterfy Webhooks
  slug: rosterfy-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/rosterfy/agentic-access/rosterfy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rosterfy-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/rosterfy/rate-limits/rosterfy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rosterfy-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/rosterfy/rules/rosterfy-rules.yml
  title: ''
  type: Spectral
  url: rules/rosterfy-rules.yml
- group: design
  href: https://artifacts.apis.io/rosterfy/vocabulary/rosterfy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rosterfy-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rosterfy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rosterfy/asyncapi/rosterfy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rosterfy-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rosterfy/conventions/rosterfy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rosterfy-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rosterfy/authentication/rosterfy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rosterfy-authentication.yml
- group: design
  href: https://artifacts.apis.io/rosterfy/errors/rosterfy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rosterfy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rosterfy/conformance/rosterfy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rosterfy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rosterfy/llms/rosterfy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rosterfy-llms.txt
- group: other
  href: https://artifacts.apis.io/rosterfy/a2a/rosterfy-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rosterfy-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rosterfy/well-known/rosterfy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rosterfy-well-known.yml
- group: other
  href: https://artifacts.apis.io/rosterfy/hosts/rosterfy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rosterfy-hosts.yml
- group: other
  href: https://artifacts.apis.io/rosterfy/vendors/rosterfy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rosterfy-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://www.rosterfy.com/platform/sandbox/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rosterfy.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rosterfy.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.rosterfy.com/resources-hub/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.rosterfy.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.rosterfy.com/api-docs/openapi.md
- group: auth
  href: https://artifacts.apis.io/rosterfy/security/rosterfy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rosterfy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rosterfy.com
created: '2026-12-20'
description: Rosterfy provides volunteer management software for large volunteer and workforce teams. The platform automates recruiting, onboarding, training, scheduling, communications, rewards, and reporting, helping organizations such as nonprofits, cities, major events, sporting federations, hospitals, universities, emergency services, and corporations manage hundreds to thousands of volunteers. It includes features like AI‑assisted assistance, compliance tracking, and impact analytics.
image: https://www.rosterfy.com/wp-content/uploads/2025/12/Automations-1.webp
layout: provider
modified: '2026-12-20'
name: Rosterfy
nav: Providers
network: true
overview: 'Rosterfy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account Module API, Authentication API, Automatic Rostering API, and 14 more. Tagged areas include Volunteer Management, Non-Profit, Cities, Event, and Scheduling.


  The Rosterfy catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Rosterfy''s developer surface includes authentication, sandbox, pricing, engineering blog, documentation, API reference, and 17 more developer resources.'
random_paper: 14
rate_limits:
- limit_count: 3
  name: Rosterfy Rate Limits
  slug: rosterfy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Rosterfy API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 4
  slug: rosterfy-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.2
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 63.2
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rosterfy Authentication
  slug: rosterfy-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Rosterfy Domain Security
  slug: rosterfy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: rosterfy-allocate-item-and-mark-collected
  slug: rosterfy-allocate-item-and-mark-collected
  url: https://artifacts.apis.io/rosterfy/skills/rosterfy-allocate-item-and-mark-collected.md
- name: rosterfy-create-and-read-report
  slug: rosterfy-create-and-read-report
  url: https://artifacts.apis.io/rosterfy/skills/rosterfy-create-and-read-report.md
- name: rosterfy-create-submit-form
  slug: rosterfy-create-submit-form
  url: https://artifacts.apis.io/rosterfy/skills/rosterfy-create-submit-form.md
- name: rosterfy-create-user-and-add-to-groups
  slug: rosterfy-create-user-and-add-to-groups
  url: https://artifacts.apis.io/rosterfy/skills/rosterfy-create-user-and-add-to-groups.md
slug: rosterfy
tags:
- Volunteer Management
- Non-Profit
- Cities
- Event
- Scheduling
- Artificial Intelligence
- Compliance
website: https://www.rosterfy.com
---
