---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 5.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful phishing threat intelligence API. Look up URL/host reputation, run real-time SEER-engine URL scans (async url/scan and blocking url/scansync), pull forensic downloads (screenshot/html/text) by
  name: SlashNext On-demand Threat Intelligence (OTI) API
  slug: slashnext-on-demand-threat-intelligence-oti-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://slashnext.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.varonis.com/platform/email-security
- group: design
  href: https://artifacts.apis.io/slashnext/lifecycle/slashnext-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/slashnext-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/slashnext/authentication/slashnext-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slashnext-authentication.yml
- group: design
  href: https://artifacts.apis.io/slashnext/conventions/slashnext-conventions.yml
  title: ''
  type: Conventions
  url: conventions/slashnext-conventions.yml
- group: design
  href: https://artifacts.apis.io/slashnext/errors/slashnext-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/slashnext-error-codes.yml
- group: auth
  href: https://artifacts.apis.io/slashnext/security/slashnext-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slashnext-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/slashnext/llms/slashnext-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slashnext-llms.txt
created: '2026-07-17'
description: SlashNext is an AI-native phishing and social-engineering threat detection company founded by Atif Mushtaq (an architect of FireEye's core malware sandbox). Its Real-Time Phishing Threat Intelligence is delivered through the SlashNext On-demand Threat Intelligence (OTI) REST API at oti.slashnext.cloud, which offers URL and host reputation lookups, real-time cloud SEER-engine URL scanning in both asynchronous and blocking modes, and forensic downloads (screenshot, HTML, and rendered text) keyed by scan id, plus per-tenant API quota status. Responses are available as JSON, CSV, or plaintext and every request authenticates with a per-tenant API key passed as the authkey parameter. SlashNext was acquired by Varonis Systems in August 2025 and its detection capabilities are being integrated into the Varonis Email Security and MDDR platform.
image: https://slashnext.com/wp-content/uploads/2021/03/SlashNext-Logo.png
layout: provider
modified: '2026-07-21'
name: SlashNext
nav: Providers
network: true
overview: 'SlashNext is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Phishing, and Threat Intelligence.


  SlashNext''s developer surface includes documentation, authentication, and 6 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.74
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/slashnext/slashnext-2026-09-02T155829.png
security:
- kind: authentication
  name: SlashNext Authentication
  slug: slashnext-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SlashNext Domain Security
  slug: slashnext-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: slashnext
tags:
- Company
- Security
- Cybersecurity
- Phishing
- Threat Intelligence
- Email Security
- Anti-Phishing
website: https://slashnext.com
---
