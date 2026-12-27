---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Boostup Agentic Access
  operation_count: 3
  slug: boostup-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- baseURL: https://app.boostup.ai/export
  baseurl_source: declared
  description: The Export API from Boostup — 3 operation(s) for export.
  name: Boostup Export API
  slug: boostup-export-api
arazzos:
- description: Pull the first page of Opportunities, Accounts, and Forecast Submissions out of the Boostup / Terret Export API in one run, ready to page through with limit/skip.
  name: Export all Boostup revenue data
  slug: boostup-export-all-revenue-data
artifact_total: 13
collections:
- collection_type: open
  name: Boostup Export API
  slug: open-boostup-export-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.terret.ai/resources/rss.xml
- group: other
  href: https://artifacts.apis.io/boostup/capabilities/boostup-capability-edges.yml
  title: Boostup Business Capability Map
  type: CapabilityMap
  url: capabilities/boostup-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/boostup/arazzo/boostup-export-all-revenue-data.yml
  title: ''
  type: Arazzo
  url: arazzo/boostup-export-all-revenue-data.yml
- group: agent
  href: https://artifacts.apis.io/boostup/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/boostup/overlays/boostup-export-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/boostup-export-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/boostup/llms/boostup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boostup-llms.txt
- group: agent
  href: https://artifacts.apis.io/boostup/mcp/boostup-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/boostup-mcp.yml
- group: design
  href: https://artifacts.apis.io/boostup/data-model/boostup-data-model.yml
  title: ''
  type: DataModel
  url: data-model/boostup-data-model.yml
- group: design
  href: https://artifacts.apis.io/boostup/conventions/boostup-conventions.yml
  title: ''
  type: Conventions
  url: conventions/boostup-conventions.yml
- group: design
  href: https://artifacts.apis.io/boostup/lifecycle/boostup-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/boostup-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/boostup/conformance/boostup-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boostup-conformance.yml
- group: design
  href: https://artifacts.apis.io/boostup/errors/boostup-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/boostup-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/boostup/agentic-access/boostup-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/boostup-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/boostup/security/boostup-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/boostup-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/boostup/security/boostup-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/boostup-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/boostup/security/boostup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boostup-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/boostup/authentication/boostup-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boostup-authentication.yml
- group: build
  href: https://artifacts.apis.io/boostup/packages/boostup-packages.yml
  title: ''
  type: Packages
  url: packages/boostup-packages.yml
- group: commercial
  href: https://artifacts.apis.io/boostup/plans/boostup-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boostup-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/boostup/rate-limits/boostup-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/boostup-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.terret.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.terret.ai/blogs
- group: docs
  title: ''
  type: Documentation
  url: https://app.boostup.ai/export/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://app.boostup.ai/export/docs/
- group: start
  title: ''
  type: SignUp
  url: https://app.boostup.ai/login
- group: start
  title: ''
  type: Login
  url: https://app.boostup.ai/login
- group: operate
  title: ''
  type: Support
  url: https://support.boostup.ai/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.terret.ai/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.terret.ai/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.boostup.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://www.terret.ai/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.terret.ai/security
- group: auth
  title: ''
  type: Security
  url: https://www.terret.ai/vulnerability-disclosure-policy/
created: '2026-07-17'
description: Boostup (now operating as Terret, terret.ai) is an AI-powered revenue intelligence platform that connects data across a company's revenue systems to analyze sales performance, forecast pipeline, and translate insights into real-time execution guidance for sales teams. Its products include Terret Nexus (an answer-to-action revenue engine that generates playbooks), Terret Forecast (pipeline forecasting), and Terret Conversation Intelligence (call analysis). For developers, Boostup exposes a public REST data-export API at app.boostup.ai/export that lets customers programmatically pull their Opportunities, Accounts, and Forecast Submissions out of the platform for in-house analysis and reporting. The API is authenticated with API keys passed in the Authorization header, returns JSON paginated in batches of up to 1000 records, and supports date-based filtering on close/create/update times. The company was surfaced as a portfolio company of Canaan Partners.
finops:
- has_sources: true
  method: derived
  name: Boostup Finops
  primary_unit: ''
  service_category: ''
  slug: boostup-finops
  template: true
image: https://terret.ai/images/nexus-og-logo-only.jpg
layout: provider
modified: '2026-10-06'
name: Boostup
nav: Providers
network: true
overview: 'Boostup publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Export API. Tagged areas include Company, Revenue Intelligence, Sales, Forecasting, and Analytics.


  The Boostup catalog on APIs.io includes 1 Spectral governance ruleset.


  Boostup''s developer surface includes authentication, engineering blog, documentation, API reference, signup flow, support, and 27 more developer resources.'
plans:
- name: Boostup Plans Pricing
  plan_count: 0
  slug: boostup-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Boostup Rate Limits
  slug: boostup-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Boostup API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: boostup-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 15.1
      score: 38.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.55
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 56.7
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/boostup/boostup-2026-07-25T203626.png
security:
- kind: authentication
  name: Boostup Authentication
  slug: boostup-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Boostup Domain Security
  slug: boostup-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Boostup Vulnerability Disclosure
  slug: boostup-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Boostup Trust Center
  slug: boostup-trust-center
  summary_line: SOC 2, CSA STAR, FIPS 140
skill_count: 1
skills:
- name: Export Boostup revenue data
  slug: boostup-export-revenue-data
  url: https://artifacts.apis.io/boostup/skills/boostup-export-revenue-data.md
slug: boostup
tags:
- Company
- Revenue Intelligence
- Sales
- Forecasting
- Analytics
- Revenue Operations
- Conversation Intelligence
- Data Export
- CRM
website: https://www.terret.ai/
---
