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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ArmorCode provides a unified exposure management platform for AI-driven vulnerability detection and remediation.
  name: Armorcode API
  slug: armorcode-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/armorcodeinc/llms/armorcodeinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/armorcodeinc-llms.txt
- group: auth
  href: https://artifacts.apis.io/armorcodeinc/well-known/armorcodeinc-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/armorcodeinc-status-security.txt
- group: agent
  href: https://artifacts.apis.io/armorcodeinc/well-known/armorcodeinc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/armorcodeinc-well-known.yml
- group: other
  href: https://artifacts.apis.io/armorcodeinc/hosts/armorcodeinc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/armorcodeinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/armorcodeinc/vendors/armorcodeinc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/armorcodeinc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.armorcode.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.armorcode.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.armorcode.com/
- group: auth
  title: ''
  type: Security
  url: https://www.armorcode.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.armorcode.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.armorcode.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.armorcode.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.armorcode.com/blog
- group: auth
  href: https://artifacts.apis.io/armorcodeinc/security/armorcodeinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/armorcodeinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.armorcode.com
- group: commercial
  href: https://artifacts.apis.io/armorcodeinc/terms/armorcodeinc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/armorcodeinc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/armorcodeinc/privacy/armorcodeinc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/armorcodeinc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/armorcodeinc/eligibility/armorcodeinc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/armorcodeinc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/armorcodeinc/ai-preferences/armorcodeinc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/armorcodeinc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/armorcodeinc/data-license/armorcodeinc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/armorcodeinc-data-license.yml
coverage:
  checked: 2026-09-26
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec could be found on any discovered host.
  evidence:
  - status: 0
    url: https://api.armorcode.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: ArmorCode is the independent control plane where AI agents help find, prioritize, and fix vulnerabilities across apps, cloud, infra, and AI. It offers a unified exposure management platform integrating risk graphs, agentic workflows, and compliance tools for enterprises.
image: https://www.armorcode.com/wp-content/uploads/2025/11/ArmorCode_default-thumb_R2_updated-11-11-25.png
layout: provider
modified: '2026-09-26'
name: Armorcodeinc
nav: Providers
network: true
overview: 'Armorcodeinc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Artificial Intelligence, Risk Management, and Exposure Management.


  Armorcodeinc''s developer surface includes support, engineering blog, and 18 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 15.1
      score: 21.4
      weight: 0.15
    base: 18.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.68
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 78.6
    operational_transparency: 23.8
  previous_composite: 19.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/armorcodeinc/armorcodeinc-2026-10-11T100326.png
security:
- kind: domain-security
  name: Armorcodeinc Domain Security
  slug: armorcodeinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: armorcodeinc
tags:
- Company
- Security
- Artificial Intelligence
- Risk Management
- Exposure Management
website: https://www.armorcode.com
---
