---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 27.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://stacks.ai/
- group: start
  title: ''
  type: SignUp
  url: https://app.stacks.ai
- group: company
  title: ''
  type: Blog
  url: https://stacks.ai/resources/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stacks.ai/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.stacks.ai
- group: operate
  title: ''
  type: Support
  url: mailto:support@stacks.ai
- group: agent
  href: https://artifacts.apis.io/stacks/llms/stacks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stacks-llms.txt
- group: agent
  href: https://artifacts.apis.io/stacks/well-known/stacks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stacks-well-known.yml
- group: auth
  href: https://artifacts.apis.io/stacks/well-known/stacks-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stacks-security.txt
- group: auth
  href: https://artifacts.apis.io/stacks/security/stacks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stacks-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stacks/security/stacks-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/stacks-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stacks/security/stacks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stacks-domain-security.yml
- group: other
  href: https://artifacts.apis.io/stacks/privacy/stacks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stacks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stacks/compliance/stacks-compliance.yml
  title: ''
  type: Attestations
  url: compliance/stacks-compliance.yml
created: '2026-07-17'
description: Stacks is an AI-native financial close and accounting platform for controllers, CFOs, and accounting teams. It automates the monthly close across existing ERPs with agentic tooling for account reconciliations and transaction matching, journal-entry posting and review, close-management checklists and approvals, and AI-powered analysis, variance explanation, and reporting. Stacks connects directly to ERP systems (Microsoft Dynamics 365, NetSuite, SAP S/4HANA, Workday), data warehouses (Snowflake, Databricks, BigQuery, Redshift), file storage, and spreadsheets, and offers an Excel add-in for manual journals. A developer API for custom reconciliation logic is announced as "coming soon." Stacks is a fintech company backed by EQT Ventures, General Catalyst, Lux Capital, Union Square Ventures, and Version One Ventures. Profile enriched by the API Evangelist pipeline from public web surfaces (no public API specification is yet available).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stacks.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.stacks.ai over HTTP.
  name: Stacks MCP Server
  slug: stacks
modified: '2026-07-21'
name: Stacks
nav: Providers
network: true
overview: 'Stacks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Accounting, Financial Close, and Reconciliation.


  Stacks'' developer surface includes signup flow, engineering blog, support, and 11 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 15.1
      score: 21.2
      weight: 0.15
    base: 13.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.06
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 9.5
  previous_composite: 14.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stacks/stacks-2026-09-02T160736.png
security:
- kind: domain-security
  name: Stacks Domain Security
  slug: stacks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Stacks Vulnerability Disclosure
  slug: stacks-vulnerability-disclosure
  summary_line: Hackerone
slug: stacks
tags:
- Company
- Fintech
- Accounting
- Financial Close
- Reconciliation
- ERP
- Artificial Intelligence
- AI Agents
website: https://stacks.ai/
---
