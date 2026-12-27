---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: build
  href: https://artifacts.apis.io/tvarit/integrations/tvarit-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tvarit-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/tvarit/conformance/tvarit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tvarit-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tvarit/llms/tvarit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tvarit-llms.txt
- group: auth
  href: https://artifacts.apis.io/tvarit/well-known/tvarit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tvarit-security.txt
- group: agent
  href: https://artifacts.apis.io/tvarit/well-known/tvarit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tvarit-well-known.yml
- group: other
  href: https://artifacts.apis.io/tvarit/hosts/tvarit-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tvarit-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://tvarit.com/wp-content/themes/tvarit/assets/media/srf-testimonial.mp4
- group: auth
  href: https://artifacts.apis.io/tvarit/security/tvarit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tvarit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tvarit/security/tvarit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tvarit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tvarit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tvarit.com/resources/documentation/
- group: operate
  title: ''
  type: Support
  url: https://tvarit.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://tvarit.com/tia-news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tvarit.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://tvarit.com/data-security/
- group: start
  title: ''
  type: SignUp
  url: https://tvarit.com/request-demo/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tvarit/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCJfogjg3LqSmXMpy6dIOsEw/featured
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/tvarit
coverage:
  checked: '2026-12-24'
  detail: TVARIT's only documentation page (tvarit.com/resources/documentation/) describes customer-delivered TiA guides whose integration is inbound plant connectors (OPC UA, MQTT, SQL, file imports); no API reference, OpenAPI, AsyncAPI, GraphQL or MCP surface is published on tvarit.com, its llms.txt names none, and api.tvarit.com does not answer.
  evidence:
  - status: 200
    url: https://tvarit.com/resources/documentation/
  - status: 200
    url: https://tvarit.com/llms.txt
  - status: 200
    url: https://tvarit.com/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: TVARIT (TVARIT GmbH, Frankfurt am Main, Germany, with technology hubs in Pune and Vadodara, India) builds TiA, a domain-aware Industrial AI platform for process and metal plants such as aluminium, casting, iron and steel, chemicals, cocoa and dairy. TiA provides prescriptive quality, energy and maintenance recommendations that aim to raise yield, stabilise quality and cut energy use. Integration with plant systems (PLC, SCADA, historian, MES, LIMS) is via OPC UA, MQTT, SQL and file imports; TVARIT documentation is delivered to customers as part of a project and no public developer API is published.
image: https://tvarit.com/wp-content/themes/tvarit/assets/img/og/tvarit-default.jpg
layout: provider
modified: '2026-12-24'
name: TVARIT
nav: Providers
network: true
overview: 'TVARIT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial AI, Manufacturing, Process Optimization, and Metal Industry.


  TVARIT''s developer surface includes documentation, support, engineering blog, signup flow, YouTube channel, and 14 more developer resources.'
plans:
- name: TVARIT Plans Pricing
  plan_count: 0
  slug: tvarit-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: TVARIT Rate Limits
  slug: tvarit-rate-limits
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 13.2
      score: 20.2
      weight: 0.15
    base: 17.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.34
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TVARIT Domain Security
  slug: tvarit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TVARIT Vulnerability Disclosure
  slug: tvarit-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tvarit
tags:
- Company
- Industrial AI
- Manufacturing
- Process Optimization
- Metal Industry
- Process Industry
- Energy Efficiency
- Quality Control
website: https://tvarit.com/
---
