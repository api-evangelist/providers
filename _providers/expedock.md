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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.expedock.com/
- group: company
  title: ''
  type: Blog
  url: https://www.expedock.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.expedock.com/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.expedock.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/expedock/security/expedock-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/expedock-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.expedock.com/security
- group: auth
  title: ''
  type: Security
  url: https://www.expedock.com/security
- group: auth
  href: https://artifacts.apis.io/expedock/security/expedock-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/expedock-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/expedock/security/expedock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/expedock-domain-security.yml
- group: other
  href: https://artifacts.apis.io/expedock/privacy/expedock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/expedock-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/expedock/compliance/expedock-compliance.yml
  title: ''
  type: Attestations
  url: compliance/expedock-compliance.yml
created: '2026-07-17'
description: Expedock is a digital business process outsourcing (BPO) and document-automation company for the logistics and freight-forwarding industry. It pairs AI-powered document automation products (FCL/LCL accounts-payable automation, monthly statement automation, and commercial invoice and packing-list data entry) with tech-enabled remote teams supported by operations managers and QA specialists. Freight forwarders, 3PLs, and supply-chain operators use Expedock to digitize shipping documents, automate back-office workflows, and scale operations without scaling headcount. Customers include Maersk, Gebrueder Weiss, and large shippers such as Nike, Adidas, Coca-Cola, and Shell. Expedock is backed by Insight Partners. The company operates a Digital BPO offering and document-automation product suite; it does not currently publish a public developer API, SDKs, or API reference documentation.
image: https://www.expedock.com/
layout: provider
modified: '2026-07-19'
name: Expedock
nav: Providers
network: true
overview: 'Expedock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Freight Forwarding, Supply Chain, and Document Automation.


  Expedock''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 15.1
      score: 21.2
      weight: 0.15
    base: 13.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.33
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/expedock/expedock-2026-07-25T213919.png
security:
- kind: domain-security
  name: Expedock Domain Security
  slug: expedock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Expedock Vulnerability Disclosure
  slug: expedock-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Expedock Trust Center
  slug: expedock-trust-center
  summary_line: SOC 2
slug: expedock
tags:
- Company
- Logistics
- Freight Forwarding
- Supply Chain
- Document Automation
- Business Process Outsourcing
- Automation
- Artificial Intelligence
website: https://www.expedock.com/
---
