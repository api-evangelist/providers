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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: platform
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.8
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.usecrunched.com/blog/
- group: auth
  href: https://artifacts.apis.io/crunched/security/crunched-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crunched-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usecrunched.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usecrunched.com
- group: operate
  title: ''
  type: Support
  url: https://www.usecrunched.com/support
- group: start
  title: ''
  type: Login
  url: https://app.usecrunched.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usecrunched.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usecrunched.com/policy
- group: auth
  href: https://artifacts.apis.io/crunched/security/crunched-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/crunched-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.usecrunched.com/security
- group: agent
  href: https://artifacts.apis.io/crunched/llms/crunched-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crunched-llms.txt
- group: commercial
  href: https://artifacts.apis.io/crunched/terms/crunched-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crunched-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crunched/privacy/crunched-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crunched-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crunched/compliance/crunched-compliance.yml
  title: ''
  type: Attestations
  url: compliance/crunched-compliance.yml
- group: other
  href: https://artifacts.apis.io/crunched/eligibility/crunched-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crunched-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/crunched/ai-preferences/crunched-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/crunched-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/crunched/data-license/crunched-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crunched-data-license.yml
created: '2026-07-17'
description: Crunched is an AI Excel analyst for power users in management consulting, investment banking, private equity, and corporate finance. Working as a native Microsoft Excel add-in (Mac and PC) and a companion PowerPoint deck reviewer, it builds fully linked financial models (DCFs, LBOs, cohort and scenario analyses) from plain-English instructions, error-checks entire workbooks, extracts and structures data from PDFs and web sources, formats spreadsheets, and generates client-ready slides with full workbook context. Every edit is tracked with a full audit trail and cited sources. Founded by Philip Borge and Michael Sakowski (ex-McKinsey private equity), Crunched is ISO 27001 and SOC 2 Type II certified and GDPR compliant, and is backed by Y Combinator, First Round Capital, and 20VC. It is distributed through the Microsoft AppSource marketplace and does not currently publish a public developer API.
image: https://www.usecrunched.com/Crunched_logo_new.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.usecrunched.com over HTTP; 3 tools listed.
  name: Crunched MCP Server
  slug: crunched
modified: '2026-10-06'
name: Crunched
nav: Providers
network: true
overview: 'Crunched is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Finance, Excel, and Spreadsheets.


  Crunched''s developer surface includes engineering blog, documentation, support, and 14 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 20.4
      score: 9.6
      weight: 0.15
    base: 21.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.39
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 12.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crunched/crunched-2026-07-25T210821.png
security:
- kind: domain-security
  name: Crunched Domain Security
  slug: crunched-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Crunched Trust Center
  slug: crunched-trust-center
  summary_line: SOC 2 Type II, ISO 27001, GDPR
slug: crunched
tags:
- Company
- Artificial Intelligence
- Finance
- Excel
- Spreadsheets
- Financial Modeling
- Investment Banking
- Private Equity
- Management Consulting
- Productivity
website: https://www.usecrunched.com/
---
