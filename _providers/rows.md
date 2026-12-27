---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Rows Agentic Access
  operation_count: 7
  slug: rows-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.rows.com/v1
  baseurl_source: declared
  description: Read and write table cell and value ranges.
  name: Rows Data API
  slug: rows-data-api
- baseURL: https://api.rows.com/v1
  baseurl_source: declared
  description: Discover folders that organize spreadsheets.
  name: Rows Folders API
  slug: rows-folders-api
- baseURL: https://api.rows.com/v1
  baseurl_source: declared
  description: List and read spreadsheets and their tables.
  name: Rows Spreadsheets API
  slug: rows-spreadsheets-api
- baseURL: https://api.rows.com/v1
  baseurl_source: declared
  description: Extract structured data from files using Rows AI Vision.
  name: Rows Vision API
  slug: rows-vision-api
- baseURL: https://api.rows.com/v1
  baseurl_source: declared
  description: Discover the workspaces available to the authenticated key.
  name: Rows Workspaces API
  slug: rows-workspaces-api
artifact_total: 21
collections:
- collection_type: open
  name: Rows Data API
  slug: open-rows-data-api
- collection_type: open
  name: Rows Data Folders API
  slug: open-rows-folders-api
- collection_type: open
  name: Rows Data Spreadsheets API
  slug: open-rows-spreadsheets-api
- collection_type: open
  name: Rows Data Vision API
  slug: open-rows-vision-api
- collection_type: open
  name: Rows Data Workspaces API
  slug: open-rows-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/rows/plans/rows-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rows-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/rows/mcp/rows-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rows-mcp.yml
- group: other
  href: https://artifacts.apis.io/rows/overlays/rows-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rows-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.rows.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.rows.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rows.com/docs/using-rows-api
- group: docs
  title: ''
  type: APIReference
  url: https://developers.rows.com/
- group: company
  title: ''
  type: Blog
  url: https://rows.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://rows.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rows.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rows.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rows
- group: operate
  title: ''
  type: ChangeLog
  url: https://rows.com/docs/whats-new-changelog
- group: build
  href: https://artifacts.apis.io/rows/packages/rows-packages.yml
  title: ''
  type: SDKs
  url: packages/rows-packages.yml
- group: build
  href: https://artifacts.apis.io/rows/packages/rows-packages.yml
  title: ''
  type: Packages
  url: packages/rows-packages.yml
- group: agent
  href: https://artifacts.apis.io/rows/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rows/llms/rows-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rows-llms.txt
- group: agent
  href: https://artifacts.apis.io/rows/well-known/rows-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rows-well-known.yml
- group: auth
  href: https://artifacts.apis.io/rows/well-known/rows-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rows-security.txt
- group: auth
  href: https://artifacts.apis.io/rows/authentication/rows-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rows-authentication.yml
- group: design
  href: https://artifacts.apis.io/rows/conventions/rows-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rows-conventions.yml
- group: design
  href: https://artifacts.apis.io/rows/lifecycle/rows-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rows-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rows/conformance/rows-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rows-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://rows.com/docs/how-do-you-manage-security
- group: auth
  href: https://artifacts.apis.io/rows/security/rows-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rows-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rows/security/rows-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rows-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://rows.com/docs/how-do-you-manage-security
- group: auth
  href: https://artifacts.apis.io/rows/security/rows-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rows-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/rows/agentic-access/rows-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rows-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rows/terms/rows-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rows-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rows/privacy/rows-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rows-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rows/compliance/rows-compliance.yml
  title: ''
  type: Attestations
  url: compliance/rows-compliance.yml
- group: other
  href: https://artifacts.apis.io/rows/eligibility/rows-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rows-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rows/data-license/rows-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rows-data-license.yml
created: '2026-07-17'
description: 'Rows is an AI-powered spreadsheet that connects to live data from dozens of business tools and lets teams build reports, dashboards and lightweight data apps without leaving a familiar grid. Beyond the app, Rows ships a public REST API (base https://api.rows.com/v1) authenticated with a Bearer API key: it exposes workspaces, folders and spreadsheets for discovery, table cell and value read-write operations for moving data in and out of a sheet, and a Vision endpoint that uses AI to extract structured tabular data from image and document files. API access is included on every plan with monthly call quotas scaling from the Free tier (500 calls/month) to Enterprise. Rows is SOC 2 Type II certified and GDPR compliant with European data residency, and joined Superhuman in 2025. It was backed by Accel.'
finops:
- has_sources: true
  method: derived
  name: Rows Finops
  primary_unit: user
  service_category: ''
  slug: rows-finops
  template: false
image: https://rows.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Rows
nav: Providers
network: true
overview: 'Rows publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Data API, Folders API, Spreadsheets API, and 2 more. Tagged areas include Company, Productivity, Spreadsheets, Data, and No-Code.


  The Rows catalog on APIs.io includes 1 Spectral governance ruleset.


  Rows'' developer surface includes documentation, API reference, engineering blog, pricing, changelog, authentication, and 28 more developer resources.'
plans:
- name: Rows Plans Pricing
  plan_count: 6
  slug: rows-plans-pricing
- name: Rows Price Estimates
  plan_count: 0
  slug: rows-price-estimates
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Rows API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: rows-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.57
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 14.3
    developer_ergonomics: 40.1
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 44.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rows/rows-2026-08-17T081656.png
security:
- kind: authentication
  name: Rows Authentication
  slug: rows-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rows Domain Security
  slug: rows-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rows Vulnerability Disclosure
  slug: rows-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Rows Trust Center
  slug: rows-trust-center
  summary_line: SOC 2 Type II, GDPR
skill_count: 2
skills:
- name: Import data from files with Rows AI Vision
  slug: rows-import-data-with-vision
  url: https://artifacts.apis.io/rows/skills/rows-import-data-with-vision.md
- name: Write data to a Rows table
  slug: rows-write-data-to-a-table
  url: https://artifacts.apis.io/rows/skills/rows-write-data-to-a-table.md
slug: rows
tags:
- Company
- Productivity
- Spreadsheets
- Data
- No-Code
- Automation
- Artificial Intelligence
- Analytics
- Business Intelligence
website: https://www.rows.com
---
