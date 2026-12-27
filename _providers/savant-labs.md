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
  band: agent-aware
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.savantlabs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.savantlabs.io/en/collections/3345890-product-walkthrough
- group: operate
  title: ''
  type: Support
  url: https://help.savantlabs.io/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.savantlabs.io/en/
- group: company
  title: ''
  type: Blog
  url: https://savantlabs.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://savantlabs.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.savantlabs.io/en/signup/
- group: start
  title: ''
  type: Login
  url: https://app.savantlabs.io/en/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://savantlabs.io/eula/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://savantlabs.io/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://savantlabs.io/trust-center/
- group: auth
  title: ''
  type: Compliance
  url: https://savantlabs.io/trust-center/
- group: operate
  href: https://artifacts.apis.io/savant-labs/changelog/savant-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/savant-labs-changelog.yml
- group: agent
  href: https://artifacts.apis.io/savant-labs/llms/savant-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/savant-labs-llms.txt
- group: design
  href: https://artifacts.apis.io/savant-labs/conformance/savant-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/savant-labs-conformance.yml
- group: auth
  href: https://artifacts.apis.io/savant-labs/security/savant-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/savant-labs-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/savant-labs/terms/savant-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/savant-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/savant-labs/privacy/savant-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/savant-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/savant-labs/compliance/savant-labs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/savant-labs-compliance.yml
- group: other
  href: https://artifacts.apis.io/savant-labs/eligibility/savant-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/savant-labs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/savant-labs/data-license/savant-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/savant-labs-data-license.yml
created: '2026-07-17'
description: Savant Labs is an agentic AI platform for business analytics, finance, and data automation. It turns AI conversations into governed, audit-ready agents that automate regulated finance workflows such as month-end close, reconciliations, tax automation, and financial consolidation, with human review and audit-ready evidence. The no-code platform combines data preparation, blending, cleansing, automation, and a Vision Agent that extracts data from PDFs and images, connecting to ERPs (SAP, Oracle, NetSuite), data warehouses, BI tools, and spreadsheets through hundreds of pre-built connectors. Savant Labs is SOC 2 Type II certified with GDPR and HIPAA support, and is used by teams at Dell Technologies, ConocoPhillips, and Rover. It was surfaced as a portfolio company of Bloomberg Beta.
image: https://savantlabs.io/wp-content/uploads/2025/10/home-banner-new.webp
layout: provider
mcp_servers:
- description: Remote MCP server at api.savantlabs.io over HTTP.
  name: Savant Labs MCP Server
  slug: savant-labs
modified: '2026-07-21'
name: Savant Labs
nav: Providers
network: true
overview: 'Savant Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Automation, AI Agents, and Finance.


  Savant Labs'' developer surface includes documentation, support, engineering blog, pricing, signup flow, changelog, and 15 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 23.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.15
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.3
    operational_transparency: 14.3
  previous_composite: 24.1
  provenance:
    conformance: first-party
    mcp: first-party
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
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/savant-labs/savant-labs-2026-09-02T154445.png
security:
- kind: domain-security
  name: Savant Labs Domain Security
  slug: savant-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Savant Labs Trust Center
  slug: savant-labs-trust-center
  summary_line: SOC 2 Type II, GDPR, HIPAA, AICPA, CASA
slug: savant-labs
tags:
- Company
- Analytics
- Automation
- AI Agents
- Finance
- Data Preparation
- No-Code
- Business Intelligence
- Tax Automation
website: https://www.savantlabs.io/
---
