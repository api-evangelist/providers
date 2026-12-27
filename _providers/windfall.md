---
access_model:
  confidence: high
  label: Contact sales — tokens issued by Windfall
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://api-docs.windfall.com/authentication/
  - https://www.windfall.com/blog/powering-real-time-ai-native-workflows-opening-the-windfall-api-to-all-customers-and-partners
  - plans/windfall-plans-pricing.yml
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Windfall Agentic Access
  operation_count: 1
  slug: windfall-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://api.windfalldata.com/v1
  baseurl_source: declared
  description: The Windfall API API from Windfall — 1 operation(s) for windfall api.
  name: Windfall API
  phrasing_intents:
  - id: enrichRecord
    intent: Enrich a person record with household and career data
    question: How do I get household and career data for a person from their name and address?
  phrasing_ops: 1
  slug: windfall-windfall-api-api
artifact_total: 12
collections:
- collection_type: open
  name: Windfall Windfall API API
  slug: open-windfall-windfall-api-api
common:
- group: other
  href: https://artifacts.apis.io/windfall/capabilities/windfall-capability-edges.yml
  title: Windfall Business Capability Map
  type: CapabilityMap
  url: capabilities/windfall-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.windfall.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/windfall/overlays/windfall-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/windfall-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.windfall.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.windfall.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.windfall.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.windfall.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.windfall.com/quickstart/
- group: company
  title: ''
  type: Blog
  url: https://www.windfall.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.windfall.com/contact
- group: start
  title: ''
  type: Login
  url: https://login.windfalldata.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.windfall.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.windfall.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/windfalldata
- group: auth
  title: ''
  type: Compliance
  url: https://www.windfall.com/security
- group: auth
  href: https://artifacts.apis.io/windfall/security/windfall-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/windfall-trust-center.yml
- group: design
  href: https://artifacts.apis.io/windfall/conformance/windfall-conformance.yml
  title: ''
  type: Conformance
  url: conformance/windfall-conformance.yml
- group: auth
  href: https://artifacts.apis.io/windfall/authentication/windfall-authentication.yml
  title: ''
  type: Authentication
  url: authentication/windfall-authentication.yml
- group: design
  href: https://artifacts.apis.io/windfall/conventions/windfall-conventions.yml
  title: ''
  type: Conventions
  url: conventions/windfall-conventions.yml
- group: design
  href: https://artifacts.apis.io/windfall/lifecycle/windfall-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/windfall-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/windfall/rate-limits/windfall-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/windfall-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/windfall/sandbox/windfall-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/windfall-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/windfall/mcp/windfall-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/windfall-mcp.yml
- group: agent
  href: https://artifacts.apis.io/windfall/skills/windfall-enrich-person-record.md
  title: ''
  type: AgentSkill
  url: skills/windfall-enrich-person-record.md
- group: agent
  href: https://artifacts.apis.io/windfall/skills/windfall-sandbox-integration-test.md
  title: ''
  type: AgentSkill
  url: skills/windfall-sandbox-integration-test.md
- group: agent
  href: https://artifacts.apis.io/windfall/llms/windfall-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/windfall-llms.txt
- group: agent
  href: https://artifacts.apis.io/windfall/agentic-access/windfall-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/windfall-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/windfall/security/windfall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/windfall-domain-security.yml
- group: build
  href: https://artifacts.apis.io/windfall/packages/windfall-packages.yml
  title: ''
  type: Packages
  url: packages/windfall-packages.yml
- group: commercial
  href: https://artifacts.apis.io/windfall/plans/windfall-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/windfall-plans-pricing.yml
- group: other
  title: ''
  type: UseCases
  url: https://api-docs.windfall.com/business-use-cases/
- group: build
  title: ''
  type: CodeExamples
  url: https://api-docs.windfall.com/examples/
- group: company
  title: ''
  type: News
  url: https://www.windfall.com/company/news
- group: build
  title: ''
  type: Integrations
  url: https://www.windfall.com/partners
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/windfall-data/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/windfalldata
- group: company
  title: ''
  type: Website
  url: https://windfall.com
- group: commercial
  href: https://artifacts.apis.io/windfall/terms/windfall-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/windfall-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/windfall/privacy/windfall-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/windfall-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/windfall/compliance/windfall-compliance.yml
  title: ''
  type: Attestations
  url: compliance/windfall-compliance.yml
- group: other
  href: https://artifacts.apis.io/windfall/eligibility/windfall-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/windfall-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/windfall/data-license/windfall-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/windfall-data-license.yml
created: '2026-07-17'
description: Windfall is an AI-powered people intelligence platform that helps go-to-market teams personalize workflows with wealth and career data, serving 1,500+ organizations across finance, retail, education, healthcare, and nonprofits. The Windfall API delivers enriched household and career data for a single person record in real time — submit basic PII and receive JSON in one HTTPS request. One operation (enrichRecord) returns up to 32 documented household fields (net worth and its confidence bounds, property, life events, philanthropy, political giving, financial signals) and 26 career fields (job title and level, job-change signals, employer firmographics, LinkedIn URL), with availability set by the customer's plan. US coverage only; the database is rebuilt weekly; rate limited to 5 requests/second; and a non-billed sandbox with 15 deterministic fictitious personas and a header-driven error simulator mirrors production for integration testing. Access is contractual — tokens are issued
  by Windfall and API credits were bundled into existing subscriptions when the API opened to all customers and partners in May 2026.
finops:
- has_sources: true
  method: derived
  name: Windfall Finops
  primary_unit: ''
  service_category: ''
  slug: windfall-finops
  template: true
image: https://api-docs.windfall.com/static/favicon.png
layout: provider
modified: '2026-10-06'
name: Windfall
nav: Providers
network: true
overview: 'Windfall publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Data Enrichment, Wealth Data, and People Intelligence.


  The Windfall catalog on APIs.io includes 1 Spectral governance ruleset.


  Windfall''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, sandbox, and 35 more developer resources.'
plans:
- name: Windfall Plans Pricing
  plan_count: 0
  slug: windfall-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Windfall Rate Limits
  slug: windfall-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Windfall API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: windfall-rules
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.67
  coverage:
    artifact_dirs: 39
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 67.4
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/windfall/windfall-2026-08-17T082920.png
security:
- kind: authentication
  name: Windfall Authentication
  slug: windfall-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Windfall Domain Security
  slug: windfall-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Windfall Trust Center
  slug: windfall-trust-center
  summary_line: SOC 2 Type 2, CCPA / California registered data broker
skill_count: 2
skills:
- name: Enrich a person record with Windfall
  slug: windfall-enrich-person-record
  url: https://artifacts.apis.io/windfall/skills/windfall-enrich-person-record.md
- name: Test a Windfall integration against the sandbox
  slug: windfall-sandbox-integration-test
  url: https://artifacts.apis.io/windfall/skills/windfall-sandbox-integration-test.md
slug: windfall
tags:
- Company
- Fintech
- Data Enrichment
- Wealth Data
- People Intelligence
- Career Data
- Identity Resolution
- Sales Intelligence
- Marketing
- Data
- Net Worth
- Sales
website: https://www.windfall.com
---
