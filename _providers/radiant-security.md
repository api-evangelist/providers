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
- group: auth
  href: https://artifacts.apis.io/radiant-security/security/radiant-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radiant-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://radiantsecurity.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://help.radiantsecurity.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.radiantsecurity.ai/welcome-to-radiant/get-started
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.radiantsecurity.ai/
- group: operate
  title: ''
  type: Support
  url: https://help.radiantsecurity.ai/welcome-to-radiant/support/get-help
- group: company
  title: ''
  type: Blog
  url: https://radiantsecurity.ai/blog/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.radiantsecurity.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://radiantsecurity.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://radiantsecurity.ai/service-agreement/
- group: start
  title: ''
  type: Login
  url: https://app.radiantsecurity.ai/
- group: agent
  href: https://artifacts.apis.io/radiant-security/llms/radiant-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/radiant-security-llms.txt
created: '2026-07-17'
description: Radiant Security is an AI-powered Security Operations Center (SOC) platform that automates alert triage, investigation, and response so security teams can scale coverage without adding headcount. Founded in 2021 and headquartered in the SF Bay Area with offices in Tel Aviv and Sao Paulo, Radiant ingests alerts from 120+ security tools across email, endpoint, identity, network, cloud, insider-threat, SIEM, WAF, DLP, and OT/IoT sources, triages 100% of them with transparent AI reasoning, and escalates only genuine risks to analysts. It pairs automated investigation with integrated, SIEM-cost-free log management (unlimited retention with customer S3 buckets) and one-click response actions. The product is delivered as a hosted SaaS console; its public surface is product documentation and inbound connectors rather than a developer-facing REST API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/radiant-security.png
layout: provider
modified: '2026-07-20'
name: Radiant Security
nav: Providers
network: true
overview: 'Radiant Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Security Operations, and SOC.


  Radiant Security''s developer surface includes documentation, getting-started guide, support, engineering blog, and 8 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 15.1
      score: 13.8
      weight: 0.15
    base: 17.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.73
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/radiant-security/radiant-security-2026-09-02T152753.png
security:
- kind: domain-security
  name: Radiant Security Domain Security
  slug: radiant-security-domain-security
  summary_line: DMARC
slug: radiant-security
tags:
- Company
- Security
- Cybersecurity
- Security Operations
- SOC
- Threat Detection
- Incident Response
- SIEM
- Log Management
- Artificial Intelligence
website: https://radiantsecurity.ai/
---
