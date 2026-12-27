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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A single GraphQL endpoint for the Filed platform. Create clients and ingest source documents into a binder, trigger tax prep and tax advisor runs and poll them to completion, read leadsheets and revie
  name: Filed API
  slug: filed-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/filed/plans/filed-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filed-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.filed.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.apps.filed.com/
- group: company
  title: ''
  type: Blog
  url: https://www.filed.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.filed.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.filed.com/early-access
- group: start
  title: ''
  type: Login
  url: https://web.apps.filed.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.filed.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.filed.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://help.filed.com/
- group: auth
  href: https://artifacts.apis.io/filed/authentication/filed-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filed-authentication.yml
- group: design
  href: https://artifacts.apis.io/filed/conventions/filed-conventions.yml
  title: ''
  type: Conventions
  url: conventions/filed-conventions.yml
- group: design
  href: https://artifacts.apis.io/filed/data-model/filed-data-model.yml
  title: ''
  type: DataModel
  url: data-model/filed-data-model.yml
- group: design
  href: https://artifacts.apis.io/filed/components/filed-components.yml
  title: ''
  type: Components
  url: components/filed-components.yml
- group: design
  href: https://artifacts.apis.io/filed/conformance/filed-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filed-conformance.yml
- group: auth
  href: https://artifacts.apis.io/filed/security/filed-trust-center.yml
  title: ''
  type: Compliance
  url: security/filed-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/filed/llms/filed-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/filed-llms.txt
- group: agent
  title: Filed MCP Server
  type: MCPServer
  url: https://mcp.apps.filed.com/mcp
- group: agent
  href: https://artifacts.apis.io/filed/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/filed/security/filed-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/filed-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/filed/security/filed-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/filed-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/filed/security/filed-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/filed-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/filed/security/filed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filed-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/filed/terms/filed-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/filed-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/filed/privacy/filed-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/filed-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/filed/eligibility/filed-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/filed-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/filed/ai-preferences/filed-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/filed-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/filed/data-license/filed-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/filed-data-license.yml
created: '2026-07-17'
description: Filed is an AI tax platform for accounting firms and tax professionals. It reads source documents (W-2s, 1099s, K-1s, brokerage statements, prior-year returns), compares them line by line against the draft return to catch errors and find optimizations, performs actual data entry into professional tax software (Drake, ProConnect, UltraTax, CCH Axcess, Lacerte, ProSeries), and evaluates 120+ tax strategies to produce client-ready tax plans with citations. Firms keep the tax software they already use; Filed sits inside the existing workflow via three products — Filed Reviewer, Filed Prep, and Filed Tax Planner. Filed exposes a GraphQL API (router.apps.filed.com/graphql), a remote MCP server, and an embeddable binder UI. Backed by Northzone, Day One Ventures, and Neo.
finops:
- has_sources: true
  method: derived
  name: Filed Finops
  primary_unit: ''
  service_category: ''
  slug: filed-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/filed.png
layout: provider
mcp_servers:
- description: Remote MCP server (OAuth via Dynamic Client Registration, no API key) exposing docs, run_batch_queries, run_batch_mutations, and get_file_upload_info. Built but not yet live in production. Detail in m
  name: Filed MCP Server
  slug: filed-mcp-server
modified: '2026-07-19'
name: Filed
nav: Providers
network: true
overview: 'Filed is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tax, Accounting, Artificial Intelligence, and Document Processing.


  Filed''s developer surface includes engineering blog, pricing, signup flow, support, authentication, and 23 more developer resources.'
plans:
- name: Filed Plans Pricing
  plan_count: 2
  slug: filed-plans-pricing
random_paper: 36
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 35.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.11
  coverage:
    artifact_dirs: 25
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 38.1
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/filed/filed-2026-07-25T214447.png
security:
- kind: authentication
  name: Filed Authentication
  slug: filed-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Filed Domain Security
  slug: filed-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Filed Vulnerability Disclosure
  slug: filed-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Filed Trust Center
  slug: filed-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2, SOC 3
skill_count: 4
skills:
- name: filed-onboard-client
  slug: filed-onboard-client
  url: https://artifacts.apis.io/filed/skills/filed-onboard-client.md
- name: filed-review-and-sign-off
  slug: filed-review-and-sign-off
  url: https://artifacts.apis.io/filed/skills/filed-review-and-sign-off.md
- name: filed-run-tax-planning
  slug: filed-run-tax-planning
  url: https://artifacts.apis.io/filed/skills/filed-run-tax-planning.md
- name: filed-run-tax-prep
  slug: filed-run-tax-prep
  url: https://artifacts.apis.io/filed/skills/filed-run-tax-prep.md
slug: filed
tags:
- Company
- Tax
- Accounting
- Artificial Intelligence
- Document Processing
- GraphQL
- Compliance
- Enterprise
website: https://www.filed.com
---
