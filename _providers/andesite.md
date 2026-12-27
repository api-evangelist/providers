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
- group: company
  title: ''
  type: Website
  url: https://andesite.ai/
- group: company
  title: ''
  type: Blog
  url: https://andesite.ai/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://andesite.ai/blog/feed/
- group: operate
  title: ''
  type: Support
  url: https://andesite.ai/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://andesite.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://andesite.ai/terms/
- group: auth
  title: ''
  type: TrustCenter
  url: https://compliancehigh.andesite.ai/home
- group: auth
  title: ''
  type: Compliance
  url: https://compliancehigh.andesite.ai/home
- group: design
  href: https://artifacts.apis.io/andesite/conformance/andesite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/andesite-conformance.yml
- group: auth
  href: https://artifacts.apis.io/andesite/security/andesite-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/andesite-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/andesite/security/andesite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/andesite-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/andesite/llms/andesite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/andesite-llms.txt
- group: other
  href: https://artifacts.apis.io/andesite/privacy/andesite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/andesite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/andesite/compliance/andesite-compliance.yml
  title: ''
  type: Attestations
  url: compliance/andesite-compliance.yml
created: '2026-07-17'
description: Andesite is a cybersecurity company building a Human+AI Security Operations Center (SOC) platform that connects human analysts, AI agents, and security data to automate and accelerate threat detection, investigation, and response. Its Decision Fabric connects data silos and organizational context, while Evidentiary AI provides audit trails for every AI-driven action. Andesite deploys as SaaS or self-managed, carries FedRAMP High Authorization and SOC 2 Type II compliance, and is a General Catalyst portfolio company operating in the defense and government sector.
image: https://andesite.ai/wp-content/uploads/2026/02/Website-Thumnail-3.jpg
layout: provider
modified: '2026-07-17'
name: Andesite
nav: Providers
network: true
overview: 'Andesite is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense Government, Cybersecurity, Security Operations, and Artificial Intelligence.


  Andesite''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 13.3
      score: 9.8
      weight: 0.15
    base: 12.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.0
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/andesite/andesite-2026-07-25T200222.png
security:
- kind: domain-security
  name: Andesite Domain Security
  slug: andesite-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Andesite Trust Center
  slug: andesite-trust-center
  summary_line: FedRAMP High, SOC 2 Type II
slug: andesite
tags:
- Company
- Defense Government
- Cybersecurity
- Security Operations
- Artificial Intelligence
- Threat Detection
- SOC
- Compliance
website: https://andesite.ai/
---
