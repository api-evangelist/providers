---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://widgera.com'', ''status'': 302, ''note'': ''declared website redirects to https://nairos.com/ — a different registrable domain (widgera.com -> nairos.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://widgera.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://widgera.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://widgera.com/terms
- group: auth
  title: ''
  type: Compliance
  url: https://widgera.com/
- group: auth
  href: https://artifacts.apis.io/widgera-inc/security/widgera-inc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/widgera-inc-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/widgera-inc/security/widgera-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/widgera-inc-domain-security.yml
created: '2026-07-17'
description: Widgera is an AI-native business platform that unifies a company's operations into what it calls "One Adaptive OS." Its AI assistants (branded Aiva) learn a business, automate workflows, build internal apps, and run customer interactions across a suite of modules that includes CRM, Chats, Drive, Analytics, and autonomous Agents. Widgera positions itself as the infrastructure layer powering operations for retail, automotive, hospitality, real estate, and service organizations, with a roster of customers across consumer electronics retail, car service, real estate, and wellness. The company is backed by 500 Global. As of this profile Widgera runs a private application backend (api.widgera.com) but publishes no public developer API, SDKs, or developer portal; its public surface is a marketing site plus Privacy and Terms pages and homepage-published compliance posture (SOC 2, ISO 27001, GDPR).
image: https://widgera.com/widgera.png
layout: provider
modified: '2026-07-21'
name: Widgera
nav: Providers
network: true
overview: Widgera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Business Operations, and Adaptive OS.
random_paper: 18
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 6.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.99
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/widgera-inc/widgera-inc-2026-09-02T170738.png
security:
- kind: domain-security
  name: Widgera Domain Security
  slug: widgera-inc-domain-security
  summary_line: TLSv1.3
- kind: trust-center
  name: Widgera Trust Center
  slug: widgera-inc-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: widgera-inc
tags:
- Company
- Artificial Intelligence
- AI Agents
- Business Operations
- Adaptive OS
- CRM
- Workflow Automation
- Enterprise Software
- Customer Interaction
website: https://widgera.com
---
