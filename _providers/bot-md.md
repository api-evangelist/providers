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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.botmd.com/security
- group: other
  href: https://artifacts.apis.io/bot-md/hosts/bot-md-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bot-md-hosts.yml
- group: other
  href: https://artifacts.apis.io/bot-md/vendors/bot-md-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bot-md-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bot-md/security/bot-md-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bot-md-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bot-md/security/bot-md-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bot-md-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.botmd.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.botmd.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.botmd.com/legal/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.botmd.com/security
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.botmd.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-11'
description: Bot MD provides a platform that enables healthcare providers to automate patient communication and streamline medical documentation workflows. Leveraging AI-driven chatbots, the service integrates with existing electronic health record (EHR) systems to deliver appointment reminders, symptom triage, and post-visit follow-ups. The company focuses on improving patient engagement while reducing administrative overhead for clinics and hospitals. It offers customizable chatbot templates, secure messaging, and analytics dashboards to monitor interaction effectiveness. Bot MD aims to enhance care coordination and support compliance with healthcare data regulations.
layout: provider
modified: '2026-12-11'
name: Bot MD
nav: Providers
network: true
overview: Bot MD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Chatbots, and Automation.
random_paper: 19
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 12.1
      score: 15.9
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.23
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 9.5
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bot MD Domain Security
  slug: bot-md-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Bot MD Trust Center
  slug: bot-md-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018
slug: bot-md
tags:
- Company
- Healthcare
- Artificial Intelligence
- Chatbots
- Automation
website: https://www.botmd.com
---
