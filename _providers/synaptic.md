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
  href: https://artifacts.apis.io/synaptic/security/synaptic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synaptic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.synaptic.build/
- group: company
  title: ''
  type: Blog
  url: https://synaptic.build/insights/index.html
- group: operate
  title: ''
  type: Support
  url: https://synaptic.build/about/contact.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://synaptic.build/privacy-policy.html
- group: other
  href: https://artifacts.apis.io/synaptic/privacy/synaptic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/synaptic-privacy-policy.yml
created: '2026-07-17'
description: Synaptic is a vertical AI solutions company that extends Salesforce and Agentforce environments with pre-built, industry-specific AI agents and applications. Its AQ Platform ships purpose-built agents for healthcare payers and providers (Provider AQ), government citizen services (Citizen AQ), and high-tech customer service (Service AQ), using a value-first methodology that promises measurable results within 30 days and full implementation within 90 days. Synaptic is a managed-delivery solutions and consulting firm rather than a self-service developer platform; as of this enrichment pass it publishes no public API, developer portal, OpenAPI, or technical documentation. Backed by Bloomberg Beta and Ribbit Capital.
image: https://synaptic.build/static/images/synaptic-og-image.png
layout: provider
modified: '2026-07-21'
name: Synaptic
nav: Providers
network: true
overview: 'Synaptic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Salesforce, and Agentforce.


  Synaptic''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.64
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/synaptic/synaptic-2026-09-02T161450.png
security:
- kind: domain-security
  name: Synaptic Domain Security
  slug: synaptic-domain-security
  summary_line: TLSv1.3 · DMARC
slug: synaptic
tags:
- Company
- Artificial Intelligence
- AI Agents
- Salesforce
- Agentforce
- Healthcare
- Government
- Enterprise Software
- Consulting
website: https://www.synaptic.build/
---
