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
- group: agent
  href: https://artifacts.apis.io/board-intelligence/llms/board-intelligence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/board-intelligence-llms.txt
- group: auth
  href: https://artifacts.apis.io/board-intelligence/well-known/board-intelligence-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/board-intelligence-support-security.txt
- group: agent
  href: https://artifacts.apis.io/board-intelligence/well-known/board-intelligence-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/board-intelligence-well-known.yml
- group: other
  href: https://artifacts.apis.io/board-intelligence/hosts/board-intelligence-hosts.yml
  title: ''
  type: Hosts
  url: hosts/board-intelligence-hosts.yml
- group: other
  href: https://artifacts.apis.io/board-intelligence/vendors/board-intelligence-vendors.yml
  title: ''
  type: Vendors
  url: vendors/board-intelligence-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.boardintelligence.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boardintelligence.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.boardintelligence.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boardintelligence.com/privacy-notice
- group: company
  title: ''
  type: Newsroom
  url: https://www.boardintelligence.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.boardintelligence.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.boardintelligence.com/
- group: auth
  href: https://artifacts.apis.io/board-intelligence/security/board-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/board-intelligence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.boardintelligence.com/
- group: commercial
  href: https://artifacts.apis.io/board-intelligence/terms/board-intelligence-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/board-intelligence-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/board-intelligence/privacy/board-intelligence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/board-intelligence-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/board-intelligence/compliance/board-intelligence-compliance.yml
  title: ''
  type: Attestations
  url: compliance/board-intelligence-compliance.yml
- group: other
  href: https://artifacts.apis.io/board-intelligence/eligibility/board-intelligence-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/board-intelligence-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/board-intelligence/ai-preferences/board-intelligence-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/board-intelligence-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/board-intelligence/data-license/board-intelligence-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/board-intelligence-data-license.yml
coverage:
  checked: '2026-10-02'
  detail: Documentation pages are rendered via JavaScript and provide no machine‑readable spec.
  evidence:
  - status: 200
    url: https://help.boardintelligence.com/support/s/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-02'
description: Board Intelligence provides board management software and services that help companies run secure, efficient board meetings, track actions, draft minutes with AI, and manage governance. Their platform includes a board portal, agenda planning, reporting tools, and entity management, serving boards across financial services, enterprises, and high‑growth companies.
image: https://www.boardintelligence.com/hubfs/Feaured%20image%20-%20Home%20page.png
layout: provider
modified: '2026-10-02'
name: Board Intelligence
nav: Providers
network: true
overview: 'Board Intelligence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Board Management, Governance, Artificial Intelligence, Board Reporting, and Entity Management.


  Board Intelligence''s developer surface includes support, engineering blog, documentation, and 17 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 19.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.08
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 21.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/board-intelligence/board-intelligence-2026-11-03T122111.png
security:
- kind: domain-security
  name: Board Intelligence Domain Security
  slug: board-intelligence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: board-intelligence
tags:
- Board Management
- Governance
- Artificial Intelligence
- Board Reporting
- Entity Management
- Professional Services
- Financial Services
- Enterprise
website: https://www.boardintelligence.com/
---
