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
  url: https://teserac.ai
- group: start
  title: ''
  type: Login
  url: https://neuron.demo.teserac.ai/auth/google
- group: operate
  title: ''
  type: Support
  url: https://www.teserac.ai/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.teserac.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/teserac-inc
- group: auth
  href: https://artifacts.apis.io/teserac/security/teserac-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teserac-domain-security.yml
- group: other
  href: https://artifacts.apis.io/teserac/privacy/teserac-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/teserac-privacy-policy.yml
created: '2026-07-17'
description: Teserac is an AI-native infrastructure intelligence company building Neuron™, a unified platform for data center observability, intelligence, and workflow automation. Neuron ingests telemetry from every system in a facility and correlates it across existing DCIM, BMS, EPMS, and ITSM platforms into a single intelligence layer, surfacing anomalies before they become incidents to protect SLAs and shrink MTTR. Its proprietary Neuron Connect™ technology auto-discovers and configures devices and supports protocols including SNMP, OPC-UA, MQTT, Redfish, REST APIs, and Niagara/Tridium. Teserac is backed by Mayfield. As of this profile the company exposes a marketing site and an authenticated product demo (neuron.demo.teserac.ai) but publishes no public developer API, OpenAPI specification, SDK, or developer documentation.
image: https://www.teserac.ai/images/apple-touch-icon.png
layout: provider
modified: '2026-07-21'
name: Teserac
nav: Providers
network: true
overview: 'Teserac is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Data Center, Observability, and Infrastructure.


  Teserac''s developer surface includes support and 6 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 10.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.0
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/teserac/teserac-2026-09-02T163209.png
security:
- kind: domain-security
  name: Teserac Domain Security
  slug: teserac-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: teserac
tags:
- Company
- Artificial Intelligence
- Data Center
- Observability
- Infrastructure
- Monitoring
- Workflow Automation
- DCIM
- Telemetry
- Mission-Critical Infrastructure
website: https://teserac.ai
---
