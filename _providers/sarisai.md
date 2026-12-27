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
- group: company
  title: ''
  type: Website
  url: https://www.saris.ai
- group: company
  title: ''
  type: Blog
  url: https://www.saris.ai/blog
- group: company
  title: ''
  type: About
  url: https://www.saris.ai/about
- group: start
  title: ''
  type: SignUp
  url: https://www.saris.ai/book-a-demo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/102858905
- group: auth
  title: ''
  type: Compliance
  url: https://www.saris.ai
- group: design
  href: https://artifacts.apis.io/sarisai/conformance/sarisai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sarisai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sarisai/security/sarisai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sarisai-domain-security.yml
created: '2026-07-17'
description: SarisAI (Saris) builds agentic AI workflow automation for banks and credit unions, automating multi-step back-office operations across lending, compliance, and operations while keeping human oversight and audit trails. Its platform runs six specialized AI agents (Document, System, Inbox, Audit & Monitoring, External, and Income & Financial Analysis) that handle document intake, income verification, data validation, borrower communication, and post-close regulatory checks across mortgage, consumer, and commercial lending. Saris integrates directly with core banking, loan origination, and document systems (Fiserv, Encompass, OnBase/Hyland, Meridian) and LLM providers (OpenAI, Anthropic, Gemini). The company is a Homebrew-backed fintech and is SOC 2, GDPR, GLBA, and CUSO certified. It is a private B2B platform with no public developer API, OpenAPI, or self-service surface; this profile captures its identity and security posture for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sarisai.png
layout: provider
modified: '2026-07-21'
name: SarisAI
nav: Providers
network: true
overview: 'SarisAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Credit Union, and AI Agents.


  SarisAI''s developer surface includes engineering blog, signup flow, and 6 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 20.4
      score: 10.2
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: glba
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sarisai/sarisai-2026-09-02T154415.png
security:
- kind: domain-security
  name: SarisAI Domain Security
  slug: sarisai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sarisai
tags:
- Company
- Fintech
- Banking
- Credit Union
- AI Agents
- Workflow Automation
- Lending
- Compliance
website: https://www.saris.ai
---
