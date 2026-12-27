---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Onsi Agentic Access
  operation_count: 20
  slug: onsi-agentic-access
  summary_line: 20 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.onsi.com
  baseurl_source: declared
  description: The members API from Onsi — 7 operation(s) for members.
  name: Onsi Members API
  slug: onsi-members-api
- baseURL: https://api.onsi.com
  baseurl_source: declared
  description: The pay API from Onsi — 9 operation(s) for pay.
  name: Onsi Pay API
  slug: onsi-pay-api
artifact_total: 13
collections:
- collection_type: open
  name: BMO Partner members API
  slug: open-onsi-members-api
- collection_type: open
  name: BMO Partner members pay API
  slug: open-onsi-pay-api
common:
- group: other
  href: https://artifacts.apis.io/onsi/capabilities/onsi-capability-edges.yml
  title: Onsi Business Capability Map
  type: CapabilityMap
  url: capabilities/onsi-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/onsi/overlays/onsi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/onsi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://onsi.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.onsi.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.onsi.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.onsi.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.onsi.com/docs/member-management/get-started
- group: operate
  title: ''
  type: Support
  url: https://onsi.com/contact
- group: company
  title: ''
  type: Blog
  url: https://onsi.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pages.onsi.com/onsi-global-privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pages.onsi.com/onsi-terms-of-use-uk-and-row
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.onsi.com/docs/changelog
- group: operate
  href: https://artifacts.apis.io/onsi/changelog/onsi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/onsi-changelog.yml
- group: agent
  href: https://artifacts.apis.io/onsi/llms/onsi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onsi-llms.txt
- group: auth
  href: https://artifacts.apis.io/onsi/authentication/onsi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onsi-authentication.yml
- group: design
  href: https://artifacts.apis.io/onsi/conventions/onsi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/onsi-conventions.yml
- group: design
  href: https://artifacts.apis.io/onsi/conventions/onsi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/onsi-conventions.yml
- group: design
  href: https://artifacts.apis.io/onsi/errors/onsi-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/onsi-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/onsi/rate-limits/onsi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/onsi-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/onsi/lifecycle/onsi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/onsi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/onsi/conformance/onsi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onsi-conformance.yml
- group: design
  href: https://artifacts.apis.io/onsi/data-model/onsi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onsi-data-model.yml
- group: start
  href: https://artifacts.apis.io/onsi/sandbox/onsi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/onsi-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/onsi/mcp/onsi-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/onsi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/onsi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/onsi/security/onsi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onsi-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/onsi/agentic-access/onsi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onsi-agentic-access.yml
created: '2026-07-17'
description: Onsi is a global technology provider and UK/EU insurance intermediary that delivers flexible, shift-linked worker benefits — on-demand ("Embedded") pay, insurance cover, and a rewards marketplace — to employers and their frontline workers. Its Partner (BMO) API lets benefit-program partners manage members (invite, read, update, replace, and offboard individually, in batches, or via full-list CSV jobs), read tiers and earned-wage balances, run on-demand pay withdrawals through a two-step intent/complete flow, and reconcile pay cycles and deductions with payroll. Authentication is an x-api-key header; requests support idempotency (x-idempotency-key, 7-day retention) and skip/take offset pagination, with a consistent code/message error envelope.
image: https://framerusercontent.com/assets/Kgx16PhdTJfIAzqiv0XeASdgeZU.jpg
layout: provider
modified: '2026-07-20'
name: Onsi
nav: Providers
network: true
overview: 'Onsi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Members API and Pay API. Tagged areas include Company, Benefits, Earned Wage Access, On-Demand Pay, and Payroll.


  The Onsi catalog on APIs.io includes 1 Spectral governance ruleset.


  Onsi''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, authentication, and 20 more developer resources.'
random_paper: 1
rate_limits:
- limit_count: 1
  name: Onsi Rate Limits
  slug: onsi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Onsi API Rules
  rule_count: 53
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 5
  slug: onsi-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 16.6
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.41
  coverage:
    artifact_dirs: 30
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 51.2
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/onsi/onsi-2026-08-07T190412.png
security:
- kind: authentication
  name: Onsi Authentication
  slug: onsi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Onsi Domain Security
  slug: onsi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Run an on-demand pay withdrawal
  slug: onsi-embedded-pay-withdrawal
  url: https://artifacts.apis.io/onsi/skills/onsi-embedded-pay-withdrawal.md
- name: Process end-of-cycle pay deductions
  slug: onsi-end-of-cycle
  url: https://artifacts.apis.io/onsi/skills/onsi-end-of-cycle.md
- name: Manage benefit-program members
  slug: onsi-manage-members
  url: https://artifacts.apis.io/onsi/skills/onsi-manage-members.md
- name: Sync a full member list via CSV job
  slug: onsi-sync-member-list-csv
  url: https://artifacts.apis.io/onsi/skills/onsi-sync-member-list-csv.md
slug: onsi
tags:
- Company
- Benefits
- Earned Wage Access
- On-Demand Pay
- Payroll
- Fintech
- Insurance
- Workforce
- Human Resources
- Health
- Employee Benefits
website: https://onsi.com
---
