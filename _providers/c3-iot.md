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
- group: other
  href: https://artifacts.apis.io/c3-iot/hosts/c3-iot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/c3-iot-hosts.yml
- group: other
  href: https://artifacts.apis.io/c3-iot/vendors/c3-iot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/c3-iot-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.c3.ai/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.c3.ai/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.c3.ai/news
- group: other
  title: ''
  type: Leadership
  url: https://www.c3.ai/company/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.c3.ai/docs/platform/latest/topic/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.c3.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.c3.ai/docs/genaiPlatform/8.11/topic/genaiPlatform-dev-quickstart-1
- group: docs
  title: ''
  type: Documentation
  url: https://docs.c3.ai/
- group: auth
  href: https://artifacts.apis.io/c3-iot/security/c3-iot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/c3-iot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.c3.ai
- group: commercial
  href: https://artifacts.apis.io/c3-iot/terms/c3-iot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/c3-iot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/c3-iot/privacy/c3-iot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/c3-iot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/c3-iot/eligibility/c3-iot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/c3-iot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/c3-iot/ai-preferences/c3-iot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/c3-iot-ai-preferences.yml
coverage:
  checked: '2026-10-06'
  detail: Docs site returns HTML and no machine‑readable OpenAPI spec (404 on /openapi.json).
  evidence:
  - status: 404
    url: https://docs.c3.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-06'
description: C3.ai (C3 IoT) provides an enterprise AI platform delivering AI-driven applications across industries such as manufacturing, energy, defense, and healthcare. The company offers a suite of products including C3 AI Studio, C3 Code, and generative AI tools, enabling customers to build, deploy, and operate AI solutions at scale. Its platform integrates data, models, and business logic, supporting use cases like demand planning, process optimization, and predictive maintenance.
image: https://c3.ai/api/media/file/og-brand-c3ai-1200x627.png?v=2026-07-06T18%3A18%3A41.867Z
layout: provider
modified: '2026-10-06'
name: C3.ai (C3 IoT)
nav: Providers
network: true
overview: 'C3.ai (C3 IoT) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Enterprise, Platform, and IoT.


  C3.ai (C3 IoT)''s developer surface includes changelog, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 17.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.89
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 51.8
    operational_transparency: 14.3
  previous_composite: 16.9
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/c3-iot/c3-iot-2026-11-03T122911.png
security:
- kind: domain-security
  name: C3.ai (C3 IoT) Domain Security
  slug: c3-iot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: c3-iot
tags:
- Company
- Artificial Intelligence
- Enterprise
- Platform
- IoT
- Industry
website: https://www.c3.ai
---
