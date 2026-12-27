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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Jestor Agentic Access
  operation_count: 8
  slug: jestor-agentic-access
  summary_line: 8 operations · 5 acting
api_count: 1
apis:
- baseURL: https://documentation.api.jestor.com/
  baseurl_source: declared
  description: The Object API from Jestor, for object.
  name: Jestor Object API
  slug: jestor-object-api
- baseURL: https://documentation.api.jestor.com/
  baseurl_source: declared
  description: The Org API from Jestor, for org.
  name: Jestor Org API
  slug: jestor-org-api
- baseURL: https://documentation.api.jestor.com/
  baseurl_source: declared
  description: The Uploads API from Jestor, for uploads.
  name: Jestor Uploads API
  slug: jestor-uploads-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/jestor/agentic-access/jestor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jestor-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/jestor/rate-limits/jestor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jestor-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/jestor/rules/jestor-rules.yml
  title: ''
  type: Spectral
  url: rules/jestor-rules.yml
- group: agent
  href: https://artifacts.apis.io/jestor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/jestor/authentication/jestor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jestor-authentication.yml
- group: design
  href: https://artifacts.apis.io/jestor/errors/jestor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jestor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jestor/conformance/jestor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jestor-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jestor/llms/jestor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jestor-llms.txt
- group: other
  href: https://artifacts.apis.io/jestor/hosts/jestor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jestor-hosts.yml
- group: other
  href: https://artifacts.apis.io/jestor/vendors/jestor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jestor-vendors.yml
- group: build
  href: https://artifacts.apis.io/jestor/packages/jestor-packages.yml
  title: ''
  type: SDKs
  url: packages/jestor-packages.yml
- group: build
  href: https://artifacts.apis.io/jestor/packages/jestor-packages.yml
  title: ''
  type: Packages
  url: packages/jestor-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blog.jestor.com/terms-of-service-jestor-02-21-2024/
- group: operate
  title: ''
  type: Support
  url: https://jestor.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jestor.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://jestor.com/plans/
- group: company
  title: ''
  type: Blog
  url: https://www1.jestor.com/blog/jestor-process/soc-2-type-2-report-at-jestor/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.jestor.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.jestor.com/reference/getting-started-with-your-api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.jestor.com/
- group: auth
  href: https://artifacts.apis.io/jestor/security/jestor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jestor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jestor.com
created: '2026-12-17'
description: Jestor provides a no-code platform that enables businesses to build custom ERP-like applications, automations, and AI-powered workflows without writing code. Their platform offers features such as AI assistance, WhatsApp integration, and a marketplace of ready-made templates for finance, construction, and other industries. The service targets companies looking to streamline operations, manage assets, and create custom forms and dashboards, all hosted on a cloud platform with extensive documentation and support resources.
layout: provider
modified: '2026-12-17'
name: Jestor
nav: Providers
network: true
overview: 'Jestor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Object API, Org API, and Uploads API. Tagged areas include ERP Integration, Workflow Automation, AI Agents, Custom Apps, and Business Operations.


  The Jestor catalog on APIs.io includes 1 Spectral governance ruleset.


  Jestor''s developer surface includes authentication, support, pricing, engineering blog, API reference, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 23
rate_limits:
- limit_count: 1
  name: Jestor Rate Limits
  slug: jestor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Jestor API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: jestor-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.84
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 8.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 60.0
    developer_ergonomics: 55.2
    discoverability: 69.6
    operational_transparency: 19.0
  previous_composite: 42.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Jestor Authentication
  slug: jestor-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Jestor Domain Security
  slug: jestor-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: jestor-untagged-record-management
  slug: jestor-untagged-record-management
  url: https://artifacts.apis.io/jestor/skills/jestor-untagged-record-management.md
slug: jestor
tags:
- ERP Integration
- Workflow Automation
- AI Agents
- Custom Apps
- Business Operations
website: https://jestor.com
---
