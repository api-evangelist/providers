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
    auth_clarity: served
    cli: na
    consent_identity: signal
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
  score: 28.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://pointone.com
- group: start
  title: ''
  type: Login
  url: https://app.pointone.com
- group: company
  title: ''
  type: Blog
  url: https://pointone.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pointone.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pointone.com/terms
- group: auth
  title: ''
  type: Security
  url: https://pointone.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://pointone.com/security
- group: design
  href: https://artifacts.apis.io/pointone/conformance/pointone-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pointone-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pointone/security/pointone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pointone-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pointone/terms/pointone-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pointone-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pointone/privacy/pointone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pointone-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pointone/compliance/pointone-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pointone-compliance.yml
- group: other
  href: https://artifacts.apis.io/pointone/eligibility/pointone-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pointone-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pointone/ai-preferences/pointone-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pointone-ai-preferences.yml
created: '2026-07-17'
description: PointOne is an AI-powered legal practice management platform that automates time entry, billing compliance, and analytics for law firms. Its products include PointOne Time (automatic cross-device time capture with AI-generated narratives), PointOne Review (pre-bill review with AI markup and collaboration), and PointOne Intelligence (time analytics and resource-allocation insights), along with automatic enforcement of Outside Counsel Guidelines. The platform syncs with billing systems including Aderant, Clio, Filevine, QuickBooks, Actionstep, Elite 3E, Surepoint, MyCase, and LeanLaw, and serves 200+ law firms. PointOne is backed by Bessemer, Y Combinator, General Catalyst, and 8VC. No public developer API is currently published; integrations are delivered as pre-built connectors.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pointone.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pointone.com over HTTP.
  name: Pointone MCP Server
  slug: pointone
modified: '2026-07-20'
name: Pointone
nav: Providers
network: true
overview: 'Pointone is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Practice Management, and Time Tracking.


  Pointone''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 19.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.23
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 9.5
  previous_composite: 21.2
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
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pointone/pointone-2026-09-02T151627.png
security:
- kind: domain-security
  name: Pointone Domain Security
  slug: pointone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pointone
tags:
- Company
- Legal
- Legal Tech
- Practice Management
- Time Tracking
- Billing
- Compliance
- Artificial Intelligence
- Law Firms
website: https://pointone.com
---
