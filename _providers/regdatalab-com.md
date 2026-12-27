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
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.regdatalab.com
  baseurl_source: declared
  description: Public, no key needed
  name: RegDataLab Discovery API
  slug: regdatalab-com-discovery-api
- baseURL: https://www.regdatalab.com
  baseurl_source: declared
  description: Tool calls (JSON-RPC over Streamable HTTP)
  name: RegDataLab MCP API
  slug: regdatalab-com-mcp-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/regdatalab-com/capabilities/regdatalab-com-capability-edges.yml
  title: RegDataLab Business Capability Map
  type: CapabilityMap
  url: capabilities/regdatalab-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/regdatalab-com/security/regdatalab-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/regdatalab-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/regdatalab-com/security/regdatalab-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regdatalab-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.regdatalab.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.regdatalab.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.regdatalab.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://www.regdatalab.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.regdatalab.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.regdatalab.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.regdatalab.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.regdatalab.com/privacy
created: '2026-11-22'
description: RegDataLab provides a conversational interface to FDA data, allowing users to query drug inspection records, warning letters, and other compliance information via chat with Claude or ChatGPT. The platform offers MCP server access, datasets, software tools, and use‑case examples for pharmaceutical companies, regulators, and developers. It includes documentation, pricing plans, a blog, and a signup portal for API keys.
layout: provider
modified: '2026-11-22'
name: RegDataLab
nav: Providers
network: true
overview: 'RegDataLab publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Discovery API and MCP API. Tagged areas include Data, Healthcare, FDA, Artificial Intelligence, and Chatbots.


  RegDataLab''s developer surface includes documentation, API reference, pricing, engineering blog, support, and 6 more developer resources.'
plans:
- name: RegDataLab Plans Pricing
  plan_count: 0
  slug: regdatalab-com-plans-pricing
random_paper: 35
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 12.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.91
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 56.0
    developer_ergonomics: 15.1
    discoverability: 80.4
    operational_transparency: 9.5
  previous_composite: 28.9
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: RegDataLab Domain Security
  slug: regdatalab-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RegDataLab Vulnerability Disclosure
  slug: regdatalab-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: regdatalab-com
tags:
- Data
- Healthcare
- FDA
- Artificial Intelligence
- Chatbots
website: https://www.regdatalab.com/
---
