---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/polsia/hosts/polsia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/polsia-hosts.yml
- group: other
  href: https://artifacts.apis.io/polsia/vendors/polsia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/polsia-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.polsia.com/
- group: company
  title: ''
  type: Website
  url: https://polsia.com/
- group: company
  title: ''
  type: About
  url: https://polsia.com/about
- group: company
  title: ''
  type: Blog
  url: https://polsia.com/blog
- group: start
  title: ''
  type: Login
  url: https://polsia.com/login
- group: operate
  title: ''
  type: Support
  url: https://polsia.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://polsia.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://polsia.com/privacy
- group: auth
  href: https://artifacts.apis.io/polsia/security/polsia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polsia-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/polsia/llms/polsia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polsia-llms.txt
- group: commercial
  href: https://artifacts.apis.io/polsia/terms/polsia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/polsia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/polsia/privacy/polsia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/polsia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/polsia/eligibility/polsia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/polsia-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/polsia/ai-preferences/polsia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/polsia-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/polsia/data-license/polsia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/polsia-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: Polsia does not publish a public developer API or machine‑readable specification.
  evidence:
  - status: 0
    url: https://api.polsia.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Polsia is an autonomous AI business-management platform marketed as "AI that runs your company while you sleep." It deploys a set of specialized AI agents — business planning, competitor research, social media, ads, email outreach, customer support, code generation, finance, and deployment — coordinated by an orchestrator to run a company's daily operations on recurring schedules for a monthly subscription plus a share of revenue generated on the platform. Founded by Ben Sera and backed by True Ventures and Sound Ventures (raised $30M at a $250M valuation in 2026), Polsia is a hosted consumer/SMB SaaS product and does not currently publish a public developer API, OpenAPI specification, SDKs, or MCP server.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/polsia.png
layout: provider
modified: '2026-07-20'
name: Polsia
nav: Providers
network: true
overview: 'Polsia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software, Artificial Intelligence, AI Agents, and Automation.


  Polsia''s developer surface includes documentation, engineering blog, support, and 14 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.48
  coverage:
    artifact_dirs: 21
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/polsia/polsia-2026-09-02T151655.png
security:
- kind: domain-security
  name: Polsia Domain Security
  slug: polsia-domain-security
  summary_line: TLSv1.3 · DMARC
slug: polsia
tags:
- Company
- Software
- Artificial Intelligence
- AI Agents
- Automation
- Business Automation
- Software-as-a-Service
- Autonomous Agents
website: https://polsia.com/
---
